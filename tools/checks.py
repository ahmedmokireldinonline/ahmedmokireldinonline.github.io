#!/usr/bin/env python3
"""Repository checks that run in CI and locally.

    python3 tools/checks.py

Fails (exit 1) on any of:
  * a local reference in either page that does not exist on disk
  * an in-page anchor that points at a missing id
  * a duplicate DOM id
  * a heading order problem (no h1, more than one h1, skipped level)
  * an <img> without alt text or intrinsic dimensions
  * EN/AR structural drift (different element skeletons)
  * a colour pair in the design tokens below WCAG AA for normal text
  * the internal phone number that must never be published
  * a GitHub link anywhere on the published pages
"""
import html.parser
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PAGES = ["index.html", "ar.html"]


def all_pages():
    """Every generated page is checked, including the per-project pages."""
    pages = list(PAGES)
    for base in ("work", "ar/work"):
        root = ROOT / base
        if root.exists():
            for f in sorted(root.rglob("index.html")):
                pages.append(str(f.relative_to(ROOT)))
    return pages
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
FORBIDDEN_NUMBERS = ["201042120623", "1042120623"]

failures = []
known = set()
notes = []


def fail(check, detail):
    key = f"{check}|{detail}"
    if key in known:
        return
    failures.append(f"[{check}] {detail}")


def load_baseline():
    """Known, accepted defects. Anything not listed here fails the build.

    The list only shrinks: fix an item, delete its line, and the check starts
    guarding it. See tools/known-issues.txt.
    """
    p = ROOT / "tools" / "known-issues.txt"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            known.add(line)


class Skeleton(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skeleton = []
        self.ids = []
        self.imgs = []
        self.headings = []
        self.refs = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.skeleton.append((tag, tuple(sorted((a.get("class") or "").split())), a.get("id") or ""))
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "img":
            self.imgs.append(a)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(int(tag[1]))
        for key in ("href", "src", "data-audio", "poster"):
            v = a.get(key)
            if v:
                self.refs.append(v)


def parse(name):
    p = Skeleton()
    p.feed((ROOT / name).read_text(encoding="utf-8"))
    return p


def check_refs(name, doc):
    for r in doc.refs:
        if r.startswith(("http://", "https://", "//", "mailto:", "tel:", "data:")):
            continue
        if r.startswith("#"):
            if r != "#" and r[1:] not in doc.ids:
                fail("anchor", f"{name}: in-page link {r} has no matching id")
            continue
        path = r.split("?")[0].split("#")[0]
        if not path:
            continue
        if path.startswith("/"):
            target = ROOT / path.lstrip("/")
        else:
            target = (ROOT / name).parent / path
        if not target.exists():
            fail("link", f"{name}: {r} does not exist in the repo")


def check_ids(name, doc):
    seen = set()
    for i in doc.ids:
        if i in seen:
            fail("dup-id", f"{name}: id '{i}' appears more than once")
        seen.add(i)


def check_headings(name, doc):
    h1 = doc.headings.count(1)
    if h1 != 1:
        fail("headings", f"{name}: expected exactly one h1, found {h1}")
    prev = 0
    for level in doc.headings:
        if prev and level > prev + 1:
            fail("headings", f"{name}: h{prev} followed directly by h{level}")
        prev = level


def check_images(name, doc):
    for a in doc.imgs:
        if "alt" not in a:
            fail("img-alt", f"{name}: {a.get('src')} has no alt attribute")
        if not (a.get("width") and a.get("height")):
            fail("img-size", f"{name}: {a.get('src')} has no width/height (layout shift)")


def check_parity(a, b):
    if a.skeleton != b.skeleton:
        for i, (x, y) in enumerate(zip(a.skeleton, b.skeleton)):
            if x != y:
                fail("parity", f"index.html and ar.html diverge at element {i}: {x} vs {y}")
                break
        if len(a.skeleton) != len(b.skeleton):
            fail("parity", f"element count differs: index.html {len(a.skeleton)} vs ar.html {len(b.skeleton)}")


def check_text_guards(name, raw):
    for n in FORBIDDEN_NUMBERS:
        if n in raw:
            fail("forbidden", f"{name}: contains the number that must never be published ({n})")
    if name in ("index.html", "ar.html") and re.search(r'https?://(www\.)?github\.com', raw):
        fail("github", f"{name}: contains a GitHub link; the owner asked for none on the home pages")


def luminance(hexcolor):
    h = hexcolor.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(fg, bg):
    a, b = luminance(fg), luminance(bg)
    hi, lo = max(a, b), min(a, b)
    return (hi + 0.05) / (lo + 0.05)


def check_contrast():
    css = ""
    for name in ("tokens.css", "styles.css"):
        f = ROOT / name
        if f.exists():
            css += f.read_text(encoding="utf-8")
    tokens = dict(re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-fA-F]{3,8})", css))
    pairs = [
        ("body text on page", "--body", "--paper"),
        ("muted text on page", "--muted", "--paper"),
        ("muted text on white", "--muted", "--white"),
        ("body text on sand", "--body", "--sand"),
        ("white on red button", "--white", "--red"),
        ("red link on white", "--red", "--white"),
        ("teal label on white", "--teal", "--white"),
        ("ink on sand", "--ink", "--sand"),
        ("white on navy", "--white", "--navy"),
    ]
    for label, fg, bg in pairs:
        if fg not in tokens or bg not in tokens:
            fail("contrast", f"missing token for {label} ({fg} or {bg})")
            continue
        r = ratio(tokens[fg], tokens[bg])
        if r < 4.5:
            fail("contrast", f"{label}: {tokens[fg]} on {tokens[bg]} = {r:.2f}:1, below AA 4.5:1")


def main():
    load_baseline()
    docs = {name: parse(name) for name in all_pages()}
    for name, doc in docs.items():
        raw = (ROOT / name).read_text(encoding="utf-8")
        check_refs(name, doc)
        check_ids(name, doc)
        check_headings(name, doc)
        check_images(name, doc)
        check_text_guards(name, raw)
    check_parity(docs["index.html"], docs["ar.html"])
    for name in docs:
        if name.startswith("work/"):
            twin = "ar/" + name
            if twin not in docs:
                fail("parity", f"{name} has no Arabic twin at {twin}")
            else:
                check_parity(docs[name], docs[twin])
    check_contrast()

    for n in notes:
        print("note:", n)
    if failures:
        print(f"\n{len(failures)} check(s) failed (not in tools/known-issues.txt):\n")
        for f in failures:
            print(" -", f)
        return 1
    print(f"all checks passed ({len(docs)} pages); {len(known)} known issue(s) tracked in tools/known-issues.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
