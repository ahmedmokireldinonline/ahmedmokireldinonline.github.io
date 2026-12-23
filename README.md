# Ahmed El Sayed Mohammed Kireldin — official site

Bilingual (Arabic / English) official site, published with GitHub Pages at
**https://ahmedmokireldinonline.github.io** — the only live host.

## How it is built

The pages are generated. Edit the content, not the HTML.

```
content/copy.py         all copy, links and prices for both languages
tools/build.py          renders index.html, ar.html, sitemap.xml, robots.txt, llms.txt
tools/brands.py         official brand marks, inlined at build time
tools/checks.py         the checks CI runs
tools/known-issues.txt  accepted defects; this list may only shrink
.github/workflows/ci.yml  rebuilds on every push and fails on drift or a new defect
```

```
python3 tools/build.py     # regenerate the site
python3 tools/checks.py    # links, anchors, duplicate ids, headings, images, EN/AR parity, contrast, guards
```

CI fails when a committed page differs from a fresh build, so the repository
can always reproduce what is deployed.

## Files served

| Path | What it is |
|---|---|
| `index.html` | English page |
| `ar.html` | Arabic page (RTL) |
| `styles.css`, `app.js` | styling and behaviour (no framework) |
| `manifest.json`, `sw.js` | PWA: installable, offline shell |
| `assets/voice/{en,ar}/01-07-*.mp3` | one voice note per service, per language |
| `assets/video/` | intro video and posters |
| `assets/programs.json` | the verified programme catalogue |
| `assets/testimonials.json` | empty until real, permitted quotes exist |
| `sitemap.xml`, `robots.txt`, `llms.txt` | crawler and assistant metadata |

## Rules the build enforces

- No invented facts: no client names, quotes, statistics, certifications or prices that cannot be pointed at.
- No GitHub links on the personal pages.
- One internal phone number must never appear; `tools/checks.py` blocks it.
- Both languages must have the same structure; the parity check fails on drift.
- Every local reference must exist (this is how the missing Arabic intro video was caught).

## Deploying

Push to `main`. GitHub Pages serves the repository root, and the workflow
verifies the build first. After a push, confirm the change on the live URL —
a commit is not a deployment.

## Contact

WhatsApp +20 101 202 5650 · ahmedmokireldin@gmail.com · Giza, Egypt
