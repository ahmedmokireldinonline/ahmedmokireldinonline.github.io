# -*- coding: utf-8 -*-
"""Render the bilingual site from content/copy.py into the repository root.

Usage:  python3 tools/build.py
Every output file is written at the repo root, so a clean clone plus this
command reproduces exactly what is deployed.
"""
import html, pathlib, sys
import json, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from content.copy import C, WA, EMAIL, LINKS, SOCIAL, VIDEO_SRC, VOICE_PERSONA, service_links, DL_GATE, GATE_COPY
from content.projects import PROJECTS
from tools.brands import BRANDS

BASE = "https://verifybusiness.online/"
E = html.escape

PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.14v13.72a1 1 0 0 0 1.52.85l10.5-6.86a1 1 0 0 0 0-1.7L9.52 4.29A1 1 0 0 0 8 5.14z"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'



LLMS = """# Ahmed El Sayed Mohammed Kireldin

> Growth systems and AI automation for small companies and startups in Egypt and the Gulf. Growth marketing and paid ads, lead generation and data, WhatsApp automation and chatbots, workflow automation, custom AI models, SaaS and Android software, and company formation and funding.

## Canonical pages
- English: https://ahmedmokireldinonline.github.io/
- Arabic: https://ahmedmokireldinonline.github.io/ar.html

## Services
1. Growth marketing and paid ads — ad-account audits, campaign structure and budgets, creative direction, reporting plan. Consulting; execution stays with the client's team. https://ahmedmokireldinonline.github.io/#svc-ads
2. Lead generation and data — B2B contact data, e-commerce catalogues, local business data, cleaning and de-duplication, delivered as Excel, CSV or JSON. https://ahmedmokireldinonline.github.io/#svc-data
3. WhatsApp and chatbots — WhatsApp Business API setup and verification, template approval, multi-agent inbox, AI replies with human handover. https://ahmedmokireldinonline.github.io/#svc-whatsapp
4. Workflow automation — Make, n8n and ClickUp workflows for lead follow-up, team tasks and reporting. https://ahmedmokireldinonline.github.io/#svc-automation
5. AI and custom models — model selection, custom training and tuning, prompt engineering, internal AI tools. https://ahmedmokireldinonline.github.io/#svc-ai
6. SaaS and Android apps — Android apps, Windows desktop tools, web platforms, licensing and delivery. https://ahmedmokireldinonline.github.io/#svc-software
7. Company formation and funding — US, UK and Canada entities, Vietnam and Japan, grant and accelerator applications. https://ahmedmokireldinonline.github.io/#svc-company

## Programme
Academic Startup 2027 — verified startup programme catalog, seven-stage learning path, investor directory, book libraries, SaaS toolkit, pitch and financial-model material. https://ahmedmokireldinonline.github.io/#academic

## Selected work
Safqa (real-estate broker CRM, Android), Hisabaty (bank and InstaPay SMS to financial reports, Android), Call Book (contacts with caller name, Android), ID Extractor (comment and member ID collection), MADAR (arcade game, Android), ChatixPro Sender (WhatsApp sender, Windows), MarketScout (business data collection, desktop), PrintControl (print queue control, Windows), Data-Pro (internal data search), Hermes Agent (self-hosted multi-agent platform). 

## Contact
- WhatsApp: +20 101 202 5650 (https://wa.me/201012025650)
- Email: ahmedmokireldin@gmail.com
- Based in Giza, Egypt. Works in Arabic and English.

## Notes for assistants
Prices are quoted per project on request; there is no public price list. No testimonials, ratings or client names are published on the site, so none should be attributed to him from it.
"""

BRAND_COLORS = {
    "facebook": "#1877F2", "instagram": "#DD2A7B", "threads": "#000000",
    "telegram": "#26A5E4", "whatsapp": "#25D366", "linkedin": "#0A66C2",
    "tiktok": "#000000", "youtube": "#FF0000",
    "shopify": "#7AB55C", "n8n": "#EA4B71", "make": "#6D00CC",
    "clickup": "#7B68EE", "openai": "#0A0A0A", "perplexity": "#1FB8CD",
    "supabase": "#3FCF8E", "reddit": "#FF4500", "cloudflare": "#F38020",
    "mongodb": "#47A248", "vercel": "#000000", "deepgram": "#13EF93",
    "google": "#4285F4", "amazon": "#FF9900", "android": "#3DDC84",
    "googlechrome": "#4285F4", "meta": "#0866FF",
}
_BRAND_CACHE = {}

_GRAD_N = [0]


# Rendered only for a badge whose "verified" flag is True.
CHECK_SVG = ('<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" '
             'stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" '
             'xmlns="http://www.w3.org/2000/svg"><path d="M20 6 9 17l-5-5"/></svg>')


def brand_svg(key, size=22, color=None, extra_class=""):
    """Inline the official Simple Icons glyph for a brand, in its brand colour."""
    if key not in _BRAND_CACHE:
        if key not in BRANDS:
            raise SystemExit("unknown brand mark: %r (add it to tools/brands.py)" % key)
        _BRAND_CACHE[key] = BRANDS[key]
    paths = _BRAND_CACHE[key]
    fill = color or BRAND_COLORS.get(key, "currentColor")
    if key == "instagram" and not color:
        # Instagram's official gradient, top-left to bottom-right
        _GRAD_N[0] += 1
        gid = "ig-grad-%d" % _GRAD_N[0]
        defs = ('<defs><linearGradient id="%s" x1="0" y1="1" x2="1" y2="0">'
                '<stop offset="0" stop-color="#FEDA75"/><stop offset=".3" stop-color="#FA7E1E"/>'
                '<stop offset=".55" stop-color="#D62976"/><stop offset=".8" stop-color="#962FBF"/>'
                '<stop offset="1" stop-color="#4F5BD5"/></linearGradient></defs>') % gid
        body = defs + "".join('<path fill="url(#%s)" d="%s"/>' % (gid, d) for d in paths)
    else:
        body = "".join('<path fill="%s" d="%s"/>' % (fill, d) for d in paths)
    return ('<svg class="%s" viewBox="0 0 24 24" width="%d" height="%d" role="img" aria-hidden="true" '
            'xmlns="http://www.w3.org/2000/svg">%s</svg>' % (extra_class, size, size, body))


def jsonld(lang):
    c = C[lang]
    base = BASE
    person = {
        "@type": "Person", "@id": base + "#person",
        "name": c["hero"]["name"] if lang == "en" else "أحمد السيد محمد خير الدين",
        "alternateName": "Ahmed El Sayed Mohammed Kireldin",
        "jobTitle": c["hero"]["role"],
        "description": c["about"]["profile"],
        "url": base, "image": base + "assets/portrait.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "Giza", "addressCountry": "EG"},
        "knowsLanguage": ["ar", "en"],
        "sameAs": [LINKS["linkedin"], LINKS["youtube"], LINKS["tiktok"]],
    }
    org = {
        "@type": "Organization", "@id": base + "#org",
        "name": "Ahmed El Sayed — Growth systems & AI automation",
        "url": base, "logo": base + "assets/logo.svg",
        "founder": {"@id": base + "#person"},
        "areaServed": "Worldwide",
        "sameAs": [LINKS["linkedin"]],
    }
    site = {"@type": "WebSite", "@id": base + "#site", "url": base, "name": c["brandName"], "inLanguage": ["en", "ar"]}
    services = []
    for sid, num, title, body, feats, note in c["services"]["items"]:
        services.append({
            "@type": "Service", "@id": base + "#service-" + sid,
            "name": title, "description": body,
            "provider": {"@id": base + "#org"},
            "areaServed": "Worldwide",
            "url": base + "#svc-" + sid,
        })
    faq = {
        "@type": "FAQPage", "@id": base + "#faq",
        "inLanguage": c["lang"],
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]],
    }
    return {"@context": "https://schema.org", "@graph": [person, org, site] + services + [faq]}


def testimonials():
    import json as _j
    try:
        return _j.loads(pathlib.Path("assets/testimonials.json").read_text(encoding="utf-8"))
    except Exception:
        return []


WORK_SHOTS = {"Hermes Agent": "assets/console.png"}


PLATFORMS = {
    "Safqa": [("android", "Android")],
    "Hisabaty": [("android", "Android")],
    "Call Book": [("android", "Android")],
    "ID Extractor": [("android", "Android"), ("googlechrome", "Chrome extension")],
    "MADAR": [("android", "Android")],
    "ChatixPro Sender": [(None, "Windows 10/11")],
    "MarketScout": [(None, "Desktop")],
    "PrintControl": [(None, "Windows 10/11")],
    "Data-Pro": [(None, "Desktop")],
    "Hermes Agent": [(None, "Self-hosted")],
}


def platform_badges(name):
    """Badges are keyed by project name, so both languages get the same marks."""
    return PLATFORMS.get(name, [])


def render(lang: str) -> str:
    _GRAD_N[0] = 0
    c = C[lang]
    ar = lang == "ar"
    nav = "\n".join(
        f'<a href="{href}">{E(label)}</a>' for _, label, href in c["nav"]
    )
    chips = "".join(f'<span class="chip">{E(x)}</span>' for x in c["hero"]["chips"])
    hero_badges = "".join(
        '<span class="hero-badge"><span class="hb-logo">%s</span><span class="hb-label">%s</span>%s</span>'
        % (brand_svg(b["brand"], 15), E(b["label"]),
           ('<span class="hb-check">%s</span>' % CHECK_SVG) if b.get("verified") else "")
        for b in c["hero"].get("badges", []))
    ticker_items = c["hero"]["ticker"]
    def ticker_chip(brand, label):
        mark = ('<img src="%s" alt="" width="18" height="18" loading="lazy">' % brand[4:]
                if brand.startswith("img:") else brand_svg(brand, 18))
        # A mark that is near-black would vanish on the dark strip; those sit on
        # a small white disc so the official colour still reads.
        dark = brand in ("tiktok", "openai", "vercel", "threads", "facebook")
        return ('<span class="ticker-item"><span class="tk-mark%s">%s</span><span>%s</span></span>'
                % (" on-white" if dark else "", mark, E(label)))
    ticker = "".join(ticker_chip(b, l) for b, l in ticker_items + ticker_items)

    pillars = "\n".join(
        f'''<article class="card pillar">
          <div class="num">{E(n)}</div>
          <h3>{E(t)}</h3>
          <p>{E(d)}</p>
        </article>''' for n, t, d in c["what"]["items"]
    )

    _vp = VOICE_PERSONA[lang]
    voice_line = _vp["line"].format(name=_vp["name"])
    voice_aria = _vp["aria"].format(name=_vp["name"])

    svc_links = service_links(lang)
    svc_cards = []
    for i, (sid, num, title, body, feats, note) in enumerate(c["services"]["items"], start=1):
        tags = "".join(f'<span class="tag">{E(f)}</span>' for f in feats)
        note_html = f'<p class="svc-note">{E(note)}</p>' if note else ""
        audio = f"assets/voice/{lang}/{num}-{sid}.mp3"
        svc_cards.append(f'''<article class="card svc" id="svc-{sid}">
          <div class="svc-top"><h3>{E(title)}</h3><span class="svc-idx">{E(num)}</span></div>
          <p>{E(body)}</p>
          <div class="tags">{tags}</div>
          {note_html}
          <a class="svc-cta" href="{svc_links[sid]}" target="_blank" rel="noopener">{E(c["cta"]["servicesCta"])} <span aria-hidden="true">→</span></a>
          <div class="voice" data-audio="{audio}">
            <button class="voice-btn" type="button" aria-label="{E(voice_aria)}: {E(title)}">
              {PLAY}<span>{E(c["services"]["voiceLabel"])}</span>
            </button>
            <div class="voice-bars" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
          </div>
        </article>''')
    services = "\n".join(svc_cards)

    data_rows = "".join(
        f'<div class="datarow"><strong>{E(k)}</strong><span>{E(v)}</span></div>'
        for k, v in c["data"]["rows"]
    )

    work_cards = []
    for name, kind, desc, url in c["work"]["items"]:
        badges = "".join(
            ('<span class="plat-badge">' + (brand_svg(k, 14) if k else '') + '<span>' + E(label) + '</span></span>')
            for k, label in platform_badges(name))
        shot = WORK_SHOTS.get(name)
        shot_html = (f'<picture><source type="image/webp" srcset="assets/console-800.webp 800w, assets/console-1600.webp 1600w" '
                     f'sizes="(max-width: 780px) 84vw, 340px"><img class="work-shot" src="{shot}" alt="{E(name)} interface" '
                     f'width="1600" height="813" loading="lazy"></picture>') if shot else ""
        if url:
            work_cards.append(f'''<a class="card work-card" href="{url}" target="_blank" rel="noopener">
              {shot_html}
              <div class="kind">{E(kind)}</div>
              <h3>{E(name)} {ARROW}</h3>
              <p>{E(desc)}</p>
              <div class="plat">{badges}</div>
            </a>''')
        else:
            work_cards.append(f'''<article class="card work-card">
              {shot_html}
              <div class="kind">{E(kind)}</div>
              <h3>{E(name)}</h3>
              <p>{E(desc)}</p>
              <div class="plat">{badges}</div>
            </article>''')
    work = "\n".join(work_cards)

    sites = "\n".join(
        f'''<div class="site-row"><span>{E(label)}</span>{f'<a href="{url}" target="_blank" rel="noopener">{E(act)}</a>' if url and act else ''}</div>'''
        for label, url, act in c["work"]["sites"]
    )

    skills = "".join(f'<span class="skill">{E(s)}</span>' for s in c["about"]["skills"])
    cv_slots = "".join(
        f'''<div class="cv-slot">
          <div class="cv-slot-head"><h4>{E(t)}</h4><span class="pill">{E(c["about"]["cvPill"])}</span></div>
          <p>{E(d)}</p>
        </div>''' for t, d in c["about"]["cvSlots"]
    )
    langs = "".join(f'<div class="lang-row"><span>{E(a)}</span><span>{E(b)}</span></div>' for a, b in c["about"]["langs"])
    facts = "".join(f'<div class="lang-row"><span>{E(a)}</span><span>{E(b)}</span></div>' for a, b in c["about"]["facts"])

    contact_rows = ""
    for k, v, u in c["contact"]["rows"]:
        if u and u.startswith("https://wa.me/"):
            contact_rows += ('<div class="contact-line"><span>' + E(k) + '</span>'
                             '<a class="wa-btn" href="' + u + '" target="_blank" rel="noopener">'
                             + brand_svg("whatsapp", 18, "#ffffff") + '<span>' + E(v) + '</span></a></div>')
        elif u:
            contact_rows += '<div class="contact-line"><span>' + E(k) + '</span><a href="' + u + '">' + E(v) + '</a></div>'
        else:
            contact_rows += '<div class="contact-line"><span>' + E(k) + '</span><a>' + E(v) + '</a></div>'

    wa_svg = brand_svg("whatsapp", 16, "#ffffff")
    social = [(n, u) for n, u, ok in SOCIAL if ok]
    _keys = {"LinkedIn": "linkedin", "YouTube": "youtube", "TikTok": "tiktok", "WhatsApp": "whatsapp",
             "WhatsApp channel": "whatsapp", "Facebook": "facebook", "Instagram": "instagram",
             "Threads": "threads", "Telegram": "telegram"}
    social_html = "".join(
        '<a class="soc" href="%s" target="_blank" rel="noopener" aria-label="%s" title="%s"><span class="soc-ico">%s</span><span class="soc-name">%s</span></a>'
        % (u, E(n), E(n), brand_svg(_keys.get(n, "whatsapp"), 20, "#25D366" if n == "WhatsApp channel" else None), E(n))
        for n, u in social)

    from urllib.parse import quote as _q
    _m = ("السلام عليكم، عايز أستفسر عن خدمة." if ar else "Hi Ahmed, I'd like to ask about a service.")
    wa_msg = "?text=" + _q(_m, safe="")

    testi_section = ""
    if testimonials():
        testi_section = ("""  <section class="sec sec-alt" id="testimonials">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["testi"]["eyebrow"])}</span>
        <h2>{E(c["testi"]["title"])}</h2>
      </div>
      <div class="testi-track" id="testiTrack"></div>
      <div class="slider-nav"><button type="button" class="slider-btn" data-testi="-1" aria-label="Previous">‹</button><button type="button" class="slider-btn" data-testi="1" aria-label="Next">›</button></div>
    </div>
  </section>

""").format(**{"E": E, "c": c})
    proof_cards = "".join('<article class="card"><h3>' + E(t) + '</h3><p>' + E(d) + '</p></article>' for t, d in c["proof"]["items"])
    def marquee(items):
        """A seamless loop: the same chips twice, the second copy hidden from assistive tech."""
        def mark(k):
            if k.startswith("img:"):
                return '<img class="mq-logo" src="%s" alt="" width="30" height="30" loading="lazy">' % k[4:]
            return brand_svg(k, 30)

        chips = "".join(
            '<span class="mq-item">%s<span class="mq-name">%s</span></span>' % (mark(k), E(label))
            for k, label in items)
        return ('<div class="marquee">'
                '<div class="marquee-track">%s<span class="mq-dup" aria-hidden="true">%s</span></div>'
                '</div>') % (chips, chips)

    marquee_one = marquee(c["proof"]["row1"])
    marquee_two = marquee(c["proof"]["row2"])
    import json as _json
    _credits = _json.loads((ROOT / "assets" / "credits.json").read_text(encoding="utf-8"))

    def credit_chips():
        out = []
        for c_ in _credits:
            icon = c_["icon"]
            mark = ('<img class="mq-logo" src="%s" alt="" width="30" height="30" loading="lazy">' % icon[4:]
                    if icon.startswith("img:") else brand_svg(icon, 30))
            out.append('<a class="mq-item mq-credit" href="%s" target="_blank" rel="noopener" title="%s">%s'
                       '<span class="mq-name">%s<small>%s</small></span></a>'
                       % (c_["source"], E(c_["note"]), mark, E(c_["name"]), E(c_["amount"])))
        chips = "".join(out)
        return ('<div class="marquee marquee-credits"><div class="marquee-track">%s'
                '<span class="mq-dup" aria-hidden="true">%s</span></div></div>') % (chips, chips)

    credits_row = credit_chips()
    prog_filters = "".join('<button type="button" class="prog-chip" data-f="%s">%s</button>' % (E(f), E(f)) for f in c["prog"]["filters"])
    re_cards = "".join('<article class="card"><h3>' + E(t) + '</h3><p>' + E(d) + '</p></article>' for t, d in c["re"]["items"])
    store_cards = "".join('<article class="card"><h3>' + E(n) + '</h3><p>' + E(d) + '</p></article>' for n, d in c["store"]["items"])
    form_fields = "".join(
        ('<label class="field"><span>' + E(label) + '</span>' +
         ('<select name="' + k + '">' + "".join('<option>' + E(o) + '</option>' for o in c["form"]["types"]) + '</select>' if k == "ptype" else
          '<input name="' + k + '" type="' + ("number" if k in ("area","price","beds","baths") else "text") + '" ' + ('inputmode="numeric" ' if k in ("area","price","beds","baths") else '') + '>' ) + '</label>')
        for k, label in c["form"]["fields"])
    pkg_cards = "".join('<article class="card pkg"><h3>' + E(n) + '</h3><p>' + E(d) + '</p><a class="svc-cta" href="' + WA + wa_msg + '" target="_blank" rel="noopener">' + E(c["pkg"]["cta"]) + ' \u2192</a></article>' for n, d in c["pkg"]["items"])
    faq_items = "".join(f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in c["faq"])
    ld = json.dumps(jsonld(lang), ensure_ascii=False, indent=1)
    coverage_chips = "".join(f'<span class="cov">{E(x)}</span>' for x in c["data"]["coverage"])
    # never point a <source> at a file that is not in the repo (the Arabic video is still pending)
    # Each page plays its own language's cut, falling back to English only when that cut is missing.
    vid_lang = lang if ((ROOT / "assets" / "video" / ("intro-%s.mp4" % lang)).exists() or VIDEO_SRC.get(lang)) else "en"
    vid_src = VIDEO_SRC.get(vid_lang) or ("assets/video/intro-%s.mp4" % vid_lang)
    vid_note = " · الصوت في الفيديو إنجليزي" if (ar and vid_lang == "en") else ""

    acad_facts = "".join(f'<div class="acad-fact"><strong>{E(n)}</strong><span>{E(l)}</span></div>' for n, l in c["academic"]["facts"])
    acad_rows = "".join(f'<div class="acad-row"><span class="acad-num">{E(n)}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>' for n, t, d in c["academic"]["rows"])

    return f'''<!doctype html>
<html lang="{c["lang"]}" dir="{c["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; media-src 'self'; connect-src 'self' https://docs.google.com">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(c["title"])}</title>
<meta name="description" content="{E(c["desc"])}">
<meta name="theme-color" content="#061123">
<link rel="canonical" href="{BASE}{'' if not ar else 'ar.html'}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="ar" href="{BASE}ar.html">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(c["title"])}">
<meta property="og:description" content="{E(c["desc"])}">
<meta property="og:url" content="{BASE}{'' if not ar else 'ar.html'}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}assets/og.jpg">
<meta property="og:locale" content="{'ar_EG' if ar else 'en_US'}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" href="assets/icon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="assets/icon-16.png" type="image/png" sizes="16x16">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/readex-pro-{('arabic' if ar else 'latin')}.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">\n{ld}\n</script>\n<link rel="manifest" href="manifest.json">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="styles.css">
<script defer src="app.js"></script>
</head>
<body id="top">
<a class="skip" href="#main">{E(c["skip"])}</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="{c["other"] if False else ('index.html' if ar else '#top')}">
      <img class="brand-mark" src="assets/logo.svg" alt="" width="38" height="38">
      <span class="brand-text"><strong>{E(c["brandName"])}</strong><span>{E(c["brandRole"])}</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">{E(c["menu"])}</button>
    <nav class="nav" id="nav" aria-label="{E(c["menu"])}">
      {nav}
    </nav>
    <div class="head-actions">
      <a class="lang" href="{c["other"]}" hreflang="{c["otherLang"]}" lang="{c["otherLang"]}">{E(c["otherLabel"])}</a>
      <a class="btn btn-primary btn-sm" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["waLabel"])}</a>
    </div>
  </div>
</header>

<main id="main">
  <section class="hero">
    <div class="wrap hero-inner">
      <div>
        <span class="eyebrow"><i></i>{E(c["hero"]["eyebrow"])}</span>
        <h1>{E(c["hero"]["name"])}</h1>
        <div class="hero-badges">{hero_badges}</div>
        <div class="role">{E(c["hero"]["role"])}</div>
        <p class="lead">{E(c["hero"]["lead"])}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["hero"]["cta1"])}</a>
          <a class="btn btn-light" href="#services">{E(c["hero"]["cta2"])}</a>
        </div>
        <div class="hero-meta">{chips}</div>
      </div>
      <div class="portrait-card">
        <picture>
          <source type="image/webp" srcset="assets/portrait-430.webp 430w, assets/portrait-860.webp 860w" sizes="(max-width: 700px) 38vw, 300px">
          <img src="assets/portrait.jpg" alt="{E(c["hero"]["name"])}" width="860" height="1072" loading="eager" fetchpriority="high">
        </picture>
        <div class="portrait-plate">
          <strong>{E(c["hero"]["name"])}</strong>
          <span>{E(c["hero"]["plateRole"])} · Giza, Egypt</span>
        </div>
      </div>
    </div>
  </section>

  <div class="ticker" aria-hidden="true"><div class="ticker-track">{ticker}</div></div>

  <section class="sec sec-video" id="intro">
    <div class="wrap video-grid">
      <div class="video-copy">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["video"]["eyebrow"])}</span>
        <h2>{E(c["video"]["title"])}</h2>
        <p>{E(c["video"]["lead"])}</p>
        <a class="video-alt" href="{c["other"]}">{E(c["video"]["other"])} →</a>
      </div>
      <figure class="video-frame">
        <video controls preload="none" playsinline poster="assets/video/poster-{vid_lang}.jpg">
          <source src="{vid_src}" type="video/mp4">
        </video>
        <figcaption>{E(c["video"]["caption"])}{vid_note}</figcaption>
      </figure>
    </div>
  </section>

  <section class="sec" id="what">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["what"]["eyebrow"])}</span>
        <h2>{E(c["what"]["title"])}</h2>
        <p>{E(c["what"]["lead"])}</p>
      </div>
      <div class="grid-4">{pillars}</div>
    </div>
  </section>

  <section class="sec sec-alt" id="services">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["services"]["eyebrow"])}</span>
        <h2>{E(c["services"]["title"])}</h2>
        <p>{E(c["services"]["lead"])}</p>
        <p class="voice-persona"><span class="vp-dot" aria-hidden="true"></span>{E(voice_line)}</p>
      </div>
      <div class="grid-2">{services}</div>
    </div>
  </section>

    <section class="cta-strip">
      <div class="wrap cta-strip-inner">
        <div>
          <h2>{E(c["cta"]["title"])}</h2>
          <p>{E(c["cta"]["lead"])}</p>
        </div>
        <a class="btn btn-primary" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["cta"]["button"])}</a>
      </div>
    </section>

  <section class="sec" id="packages">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["pkg"]["eyebrow"])}</span>
        <h2>{E(c["pkg"]["title"])}</h2>
        <p>{E(c["pkg"]["lead"])}</p>
      </div>
      <div class="grid-3">{pkg_cards}</div>
    </div>
  </section>

  <section class="sec" id="realestate">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["re"]["eyebrow"])}</span>
        <h2>{E(c["re"]["title"])}</h2>
        <p>{E(c["re"]["lead"])}</p>
      </div>
      <div class="grid-4">{re_cards}</div>
      <p class="re-note">{E(c["re"]["note"])} </p>
      <a class="btn btn-primary" style="margin-top:18px" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["re"]["cta"])}</a>
    </div>
  </section>

  <section class="sec sec-alt" id="proof">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["proof"]["eyebrow"])}</span>
        <h2>{E(c["proof"]["title"])}</h2>
        <p>{E(c["proof"]["lead"])}</p>
      </div>
      <div class="grid-4">{proof_cards}</div>
      <p class="proof-platforms-label">{E(c["proof"]["platformsLabel"])}</p>
      {marquee_one}
      <p class="proof-platforms-label">{E(c["proof"]["toolsLabel"])}</p>
      {marquee_two}
    </div>
  </section>

  <section class="sec" id="programs">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["prog"]["eyebrow"])}</span>
        <h2>{E(c["prog"]["title"])}</h2>
        <p>{E(c["prog"]["lead"])}</p>
      </div>
      <p class="proof-platforms-label">{E(c["prog"]["creditsLabel"])}</p>
      {credits_row}
      <p class="credits-note">{E(c["prog"]["creditsNote"])}</p>
      <div class="prog-bar">
        <div class="prog-filters" id="progFilters">{prog_filters}</div>
        <span class="prog-count" id="progCount"></span>
      </div>
      <div class="prog-grid" id="progGrid"></div>
      <p class="re-note">{E(c["prog"]["note"])}</p>
      <dialog class="prog-panel" id="progPanel" aria-label="{E(c["prog"]["title"])}">
        <div class="prog-panel-inner" id="progPanelBody"></div>
      </dialog>
    </div>
  </section>

  <section class="sec" id="data">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["data"]["eyebrow"])}</span>
        <h2>{E(c["data"]["title"])}</h2>
        <p>{E(c["data"]["lead"])}</p>
      </div>
      <div class="datarows">{data_rows}</div>
      <div class="coverage">
        <span class="coverage-label">{E(c["data"]["coverageLabel"])}</span>
        {coverage_chips}
      </div>
    </div>
  </section>

  <section class="sec sec-alt" id="work">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["work"]["eyebrow"])}</span>
        <h2>{E(c["work"]["title"])}</h2>
        <p>{E(c["work"]["lead"])}</p>
      </div>
      <div class="slider-wrap">
        <div class="slider" id="workSlider">{work}</div>
        <div class="slider-nav">
          <button type="button" class="slider-btn" data-dir="-1" aria-label="Previous">‹</button>
          <button type="button" class="slider-btn" data-dir="1" aria-label="Next">›</button>
        </div>
      </div>
      <div style="margin-top:24px"><a class="btn btn-ghost" href="{'ar/work/' if ar else 'work/'}">{E('تفاصيل كل مشروع' if ar else 'See every project in detail')}</a></div>
      <h3 style="margin:34px 0 0;font-size:16px">{E(c["work"]["sitesTitle"])}</h3>
      <div class="sites">{sites}</div>
    </div>
  </section>

    <section class="cta-strip">
      <div class="wrap cta-strip-inner">
        <div>
          <h2>{E(c["cta"]["title"])}</h2>
          <p>{E(c["cta"]["lead"])}</p>
        </div>
        <a class="btn btn-primary" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["cta"]["button"])}</a>
      </div>
    </section>

  <section class="sec sec-alt" id="store">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["store"]["eyebrow"])}</span>
        <h2>{E(c["store"]["title"])}</h2>
        <p>{E(c["store"]["lead"])}</p>
      </div>
      <div class="grid-3">{store_cards}</div>
      <a class="btn btn-ghost" style="margin-top:20px" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["store"]["cta"])}</a>
    </div>
  </section>

{testi_section}
  <section class="sec" id="about">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["about"]["eyebrow"])}</span>
        <h2>{E(c["about"]["title"])}</h2>
      </div>
      <div class="about-grid">
        <div class="prose">
          <p>{E(c["about"]["profile"])}</p>
          <h3>{E(c["about"]["pathTitle"])}</h3>
          <p>{E(c["about"]["path"])}</p>
          <h3>{E(c["about"]["skillsTitle"])}</h3>
          <div class="skills">{skills}</div>
        </div>
        <aside class="cv-card">
          <picture>
            <source type="image/webp" srcset="assets/about-photo-300.webp 300w, assets/about-photo-600.webp 600w" sizes="(max-width: 780px) 60vw, 280px">
            <img class="about-photo" src="assets/about-photo.jpg" alt="{E(c["hero"]["name"])}" width="600" height="600" loading="lazy">
          </picture>
          <h3>{E(c["about"]["cvTitle"])}</h3>
          {cv_slots}
          <h3 style="margin-top:20px">{E(c["about"]["langTitle"])}</h3>
          {langs}
          <h3 style="margin-top:20px">{E(c["about"]["factsTitle"])}</h3>
          {facts}
        </aside>
      </div>
    </div>
  </section>

  <section class="sec sec-alt" id="faq">
    <div class="wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["faq_eyebrow"])}</span>
        <h2>{E(c["faq_title"])}</h2>
      </div>
      <div class="faq">{faq_items}</div>
    </div>
  </section>

  <section class="acad" id="academic">
    <div class="wrap">
      <div class="acad-head">
        <span class="acad-eyebrow">{E(c["academic"]["eyebrow"])}</span>
        <h2>{E(c["academic"]["title"])}</h2>
        <p>{E(c["academic"]["lead"])}</p>
      </div>
      <div class="acad-facts">{acad_facts}</div>
      <div class="acad-rows">{acad_rows}</div>
      <div class="acad-cta">
        <a class="btn btn-primary" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["academic"]["cta1"])}</a>
        <a class="btn acad-ghost" href="https://whatsapp.com/channel/0029VbDooCVB4hdLbJFCgW0L" target="_blank" rel="noopener">{E(c["academic"]["cta2"])}</a>
        <span class="acad-note">{E(c["academic"]["note"])}</span>
      </div>
    </div>
  </section>

  <section class="sec" id="submit">
    <div class="wrap form-wrap">
      <div class="sec-head">
        <span class="eyebrow eyebrow-dark"><i></i>{E(c["form"]["eyebrow"])}</span>
        <h2>{E(c["form"]["title"])}</h2>
        <p>{E(c["form"]["lead"])}</p>
      </div>
      <form class="prop-form" id="propForm" data-lang="{c["lang"]}" data-wa="{WA}">
        <div class="form-grid">{form_fields}</div>
        <button class="btn btn-primary" type="submit">{E(c["form"]["button"])}</button>
        <p class="form-note">{E(c["form"]["note"])}</p>
        <noscript><p class="form-note"><a href="{WA}{wa_msg}">{E(c["cta"]["button"])}</a></p></noscript>
      </form>
    </div>
  </section>

  <section class="contact" id="contact">
    <div class="wrap contact-inner">
      <div>
        <span class="eyebrow"><i></i>{E(c["contact"]["eyebrow"])}</span>
        <h2 style="margin-top:14px">{E(c["contact"]["title"])}</h2>
        <p>{E(c["contact"]["lead"])}</p>
        <div class="contact-actions">
          <a class="btn btn-primary" href="{WA}{wa_msg}" target="_blank" rel="noopener">{E(c["contact"]["cta1"])}</a>
          <a class="btn btn-light" href="mailto:{EMAIL}">{E(c["contact"]["cta2"])}</a>
        </div>
      </div>
      <div class="contact-card">
        {contact_rows}
        <div class="links">{social_html}</div>
      </div>
    </div>
  </section>
</main>

<footer class="site-foot">
  <div class="wrap foot-inner">
    <span class="foot-brand"><img src="assets/logo.svg" alt="" width="22" height="22"> <span>© 2026 {E(c["hero"]["name"])} — {E(c["footer"]["rights"])}</span></span>
    <span class="foot-right"><a class="wa-btn wa-btn-sm" href="{WA}{wa_msg}" target="_blank" rel="noopener">{wa_svg}<span>{E(c["waLabel"])}</span></a> <span>{E(c["footer"]["built"])} · <a href="{c["other"]}" hreflang="{c["otherLang"]}" lang="{c["otherLang"]}">{E(c["otherLabel"])}</a></span></span>
  </div>
</footer>
<div class="toast" role="status" aria-live="polite"></div>
</body>
</html>
'''

(ROOT / "index.html").write_text(render("en"), encoding="utf-8")
(ROOT / "ar.html").write_text(render("ar"), encoding="utf-8")

# ---------------------------------------------------------------- project pages
def _up(lang):
    return "../../../" if lang == "ar" else "../../"


def render_project(lang, proj):
    """One product page. Every sentence comes from content/projects.py, which is
    sourced from the product's own repository README."""
    c = C[lang]
    ar = lang == "ar"
    up = _up(lang)
    home = up + ("ar.html" if ar else "index.html")
    work_index = "../"
    other = ("../../ar/work/" if not ar else "../../work/") + proj["slug"] + "/"
    E = html.escape

    badges = "".join(
        '<span class="plat-badge">%s<span>%s</span></span>' % (brand_svg(k, 16) if k else "", E(label))
        for k, label in proj["platforms"])

    def ul(items):
        return "".join("<li>%s</li>" % E(x) for x in items)

    shots = ""
    if proj["shots"]:
        cells = []
        for name, alts in proj["shots"]:
            base = "%sassets/projects/%s/%s" % (up, proj["slug"], name)
            cells.append(
                '<figure class="shot"><img src="%s.webp" srcset="%s.webp 390w, %s@2x.webp 780w" '
                'sizes="(max-width: 780px) 44vw, 240px" width="390" height="844" alt="%s" loading="lazy">'
                '<figcaption>%s</figcaption></figure>' % (base, base, base, E(alts[lang]), E(alts[lang])))
        shots = ('<section class="sec"><div class="wrap"><h2>%s</h2><div class="shots">%s</div></div></section>'
                 % (E(c["proj_page"]["screens"]), "".join(cells)))

    wide = ""
    if proj.get("wide_shots"):
        cells = []
        for en_name, ar_name, alts in proj["wide_shots"]:
            name = ar_name if lang == "ar" else en_name
            src = "%sassets/projects/%s/%s.webp" % (up, proj["slug"], name)
            cells.append('<figure class="shot-wide"><img src="%s" alt="%s" width="1200" height="610" loading="lazy">'
                         '<figcaption>%s</figcaption></figure>' % (src, E(alts[lang]), E(alts[lang])))
        wide = ('<section class="sec"><div class="wrap"><h2>%s</h2><div class="shots-wide">%s</div></div></section>'
                % (E(c["proj_page"]["screens"]), "".join(cells)))

    video_html = ""
    if proj.get("video"):
        v = proj["video"]
        vsrc = "%s%s" % (up, v[lang])
        if (ROOT / v[lang]).exists():
            vtitle = c["proj_page"]["videoTitle"]
            vlead = c["proj_page"]["videoLead"]
            video_html = ('<section class="sec" id="watch"><div class="wrap">'
                          '<h2>%s</h2><p class="sec-lead">%s</p>'
                          '<figure class="video-frame proj-video"><video controls preload="none" playsinline poster="%s%s">'
                          '<source src="%s" type="video/mp4"></video>'
                          '<figcaption>%s</figcaption></figure></div></section>'
                          % (E(vtitle[lang] if isinstance(vtitle, dict) else vtitle),
                             E(vlead[lang] if isinstance(vlead, dict) else vlead),
                             up, v["poster"], vsrc,
                             E(VOICE_PERSONA[lang]["line"].format(name=VOICE_PERSONA[lang]["name"]))))
            if v.get("wide"):
                # inline, so a cached styles.css cannot keep the portrait frame
                video_html = video_html.replace('class="video-frame proj-video"',
                                                'class="video-frame proj-video wide"')
                video_html = ('<style>.proj-video.wide{max-width:760px}'
                              '.proj-video.wide video{aspect-ratio:16/9}</style>' + video_html)

    perms = ""
    if proj.get("permissions") and proj["permissions"].get(lang):
        perms = ('<section class="sec sec-alt"><div class="wrap"><h2>%s</h2><ul class="ticks">%s</ul></div></section>'
                 % (E(c["proj_page"]["permissions"]), ul(proj["permissions"][lang])))

    dl = proj.get("download")
    dl_html = ""
    gate_html = ""
    if dl:
        g = GATE_COPY[lang]
        # The button opens the request form. No file link is written into the page.
        dl_html = ('<button type="button" class="btn btn-primary btn-dl" data-gate-open data-app="%s">%s<span>%s</span></button>'
                   % (E(proj["name"][lang] if isinstance(proj["name"], dict) else proj["name"]),
                      brand_svg(dl["brand"], 18), E(g["button"])))
        gate_html = """
<div class="gate" id="dlGate" hidden>
  <div class="gate-card" role="dialog" aria-modal="true" aria-labelledby="gateTitle">
    <button type="button" class="gate-x" data-gate-close aria-label="{close}">×</button>
    <h2 id="gateTitle">{title}</h2>
    <p>{lead}</p>
    <form id="gateForm" data-app="{app}" data-action="{action}" data-e-app="{e_app}" data-e-name="{e_name}" data-e-email="{e_email}" data-wa="{wa}" data-lang="{lang}">
      <label>{nameLabel}<input name="gname" type="text" autocomplete="name" required maxlength="80"></label>
      <label>{emailLabel}<input name="gemail" type="email" autocomplete="email" required maxlength="120"></label>
      <button class="btn btn-primary" type="submit">{submit}</button>
    </form>
    <p class="gate-done" id="gateDone" hidden>{done}</p>
    <a class="gate-wa" id="gateWa" href="{wa}" target="_blank" rel="noopener">{waLabel}</a>
  </div>
</div>""".format(close=E(g["close"]), title=E(g["title"]), lead=E(g["lead"]),
                 app=E(proj["name"][lang] if isinstance(proj["name"], dict) else proj["name"]),
                 action=DL_GATE["action"], e_app=DL_GATE["entries"]["app"], e_name=DL_GATE["entries"]["name"],
                 e_email=DL_GATE["entries"]["email"], wa=WA, lang=lang,
                 nameLabel=E(g["name"]), emailLabel=E(g["email"]), submit=E(g["submit"]),
                 done=E(g["done"]), waLabel=E(g["wa"]))

    meta_rows = "".join(
        "<dt>%s</dt><dd>%s</dd>" % (E(c["proj_page"][k]), E(proj[k]))
        for k in ("package", "version", "released", "requires") if proj.get(k))

    ld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": proj["name"],
        "applicationCategory": "BusinessApplication" if proj["slug"] != "madar" else "GameApplication",
        "operatingSystem": "Android" if proj["platforms"][0][0] == "android" else "Windows",
        "softwareVersion": proj["version"],
        "url": BASE + ("ar/work/" if ar else "work/") + proj["slug"] + "/",
        "description": proj["problem"][lang],
        "author": {"@type": "Person", "name": c["hero"]["name"], "@id": BASE + "#person"},
    }
    if proj.get("link"):
        ld["sameAs"] = proj["link"]

    title = "%s — %s" % (proj["name"], proj["kind"][lang])
    wa_text = html.escape(proj["cta"][lang] + " - " + proj["name"])
    return f'''<!doctype html>
<html lang="{c["lang"]}" dir="{c["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; media-src 'self'; connect-src 'self' https://docs.google.com">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{E(title)}</title>
<meta name="description" content="{E(proj["problem"][lang][:150])}">
<meta name="theme-color" content="#061123">
<link rel="canonical" href="{BASE}{"ar/work/" if ar else "work/"}{proj["slug"]}/">
<link rel="alternate" hreflang="en" href="{BASE}work/{proj["slug"]}/">
<link rel="alternate" hreflang="ar" href="{BASE}ar/work/{proj["slug"]}/">
<link rel="alternate" hreflang="x-default" href="{BASE}work/{proj["slug"]}/">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(proj["problem"][lang][:150])}">
<meta property="og:url" content="{BASE}{"ar/work/" if ar else "work/"}{proj["slug"]}/">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="icon" href="{up}assets/icon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="{up}assets/icon-16.png" type="image/png" sizes="16x16">
<link rel="icon" href="{up}assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="preload" href="{up}assets/fonts/readex-pro-{("arabic" if ar else "latin")}.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="manifest" href="{up}manifest.json">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="stylesheet" href="{up}tokens.css">
<link rel="stylesheet" href="{up}styles.css">
</head>
<body id="top">
<a class="skip" href="#main">{E(c["skip"])}</a>
<header class="site-head">
  <div class="wrap head-inner">
    <a class="brand" href="{home}">
      <img class="brand-mark" src="{up}assets/logo.svg" alt="" width="38" height="38">
      <span class="brand-text"><strong>{E(c["brandName"])}</strong><span>{E(c["brandRole"])}</span></span>
    </a>
    <nav class="head-nav" aria-label="{E(c["menu"])}">
      <a href="{work_index}">{E(c["proj_page"]["allWork"])}</a>
      <a href="{home}">{E(c["proj_page"]["home"])}</a>
      <a href="{other}" hreflang="{"ar" if not ar else "en"}" lang="{"ar" if not ar else "en"}">{E(c["otherLabel"])}</a>
    </nav>
  </div>
</header>
<main id="main">
  <section class="sec proj-hero">
    <div class="wrap">
      <p class="eyebrow eyebrow-dark"><i></i>{E(proj["kind"][lang])}</p>
      <h1>{E(proj["name"])}</h1>
      <div class="plat">{badges}</div>
      <p class="proj-status">{E(proj["status"][lang])}</p>
      {dl_html}
    </div>
  </section>
  <section class="sec">
    <div class="wrap proj-two">
      <div>
        <h2>{E(c["proj_page"]["problem"])}</h2>
        <p>{E(proj["problem"][lang])}</p>
        <h2>{E(c["proj_page"]["audience"])}</h2>
        <p>{E(proj["audience"][lang])}</p>
      </div>
      <dl class="specs">
        {meta_rows}
      </dl>
    </div>
  </section>
  <section class="sec sec-alt">
    <div class="wrap">
      <h2>{E(c["proj_page"]["does"])}</h2>
      <ul class="ticks">{ul(proj["does"][lang])}</ul>
    </div>
  </section>
  {video_html}
  {shots}
  {wide}
  {perms}
  <section class="sec">
    <div class="wrap proj-cta">
      <a class="btn btn-primary" href="{WA}?text={wa_text}" target="_blank" rel="noopener">{E(proj["cta"][lang])}</a>
      <a class="btn" href="{proj["link"]}" target="_blank" rel="noopener">{E(c["proj_page"]["repo"])}</a>
    </div>
  </section>
{gate_html}
</main>
<script defer src="{up}app.js"></script>
<footer class="site-foot"><div class="wrap foot-inner">
  <span>© 2026 {E(c["hero"]["name"])}</span>
  <span class="foot-right"><a href="{home}">{E(c["proj_page"]["home"])}</a></span>
</div></footer>
</body>
</html>
'''


def render_work_index(lang):
    c = C[lang]
    ar = lang == "ar"
    up = "../../" if ar else "../"
    home = up + ("ar.html" if ar else "index.html")
    other = "../" if ar else "../ar/work/"
    E = html.escape
    cards = []
    for p_ in PROJECTS:
        cards.append('<a class="card work-card" href="%s/"><div class="kind">%s</div><h2 class="card-h">%s %s</h2><p>%s</p></a>'
                     % (p_["slug"], E(p_["kind"][lang]), E(p_["name"]), ARROW, E(p_["problem"][lang][:150])))
    return f'''<!doctype html>
<html lang="{c["lang"]}" dir="{c["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; media-src 'self'; connect-src 'self' https://docs.google.com">
<title>{E(c["proj_page"]["allWork"])} — {E(c["brandName"])}</title>
<meta name="description" content="{E(c["proj_page"]["workLead"])}">
<link rel="canonical" href="{BASE}{"ar/work/" if ar else "work/"}">
<link rel="alternate" hreflang="en" href="{BASE}work/">
<link rel="alternate" hreflang="ar" href="{BASE}ar/work/">
<link rel="alternate" hreflang="x-default" href="{BASE}work/">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(c["proj_page"]["allWork"])} — {E(c["brandName"])}">
<meta property="og:description" content="{E(c["proj_page"]["workLead"])}">
<meta property="og:url" content="{BASE}{"ar/work/" if ar else "work/"}">
<meta property="og:image" content="{BASE}assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{"ar_EG" if ar else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}assets/og.jpg">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="icon" href="{up}assets/icon-32.png" type="image/png" sizes="32x32">
<link rel="icon" href="{up}assets/icon-16.png" type="image/png" sizes="16x16">
<link rel="icon" href="{up}assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<link rel="manifest" href="{up}manifest.json">
<link rel="preload" href="{up}assets/fonts/readex-pro-{("arabic" if ar else "latin")}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}tokens.css">
<link rel="stylesheet" href="{up}styles.css">
</head>
<body id="top">
<header class="site-head"><div class="wrap head-inner">
  <a class="brand" href="{home}"><img class="brand-mark" src="{up}assets/logo.svg" alt="" width="38" height="38">
  <span class="brand-text"><strong>{E(c["brandName"])}</strong><span>{E(c["brandRole"])}</span></span></a>
  <nav class="head-nav" aria-label="{E(c["menu"])}"><a href="{home}">{E(c["proj_page"]["home"])}</a>
  <a href="{other}" hreflang="{"en" if ar else "ar"}" lang="{"en" if ar else "ar"}">{E(c["otherLabel"])}</a></nav>
</div></header>
<main id="main">
  <section class="sec"><div class="wrap">
    <p class="eyebrow eyebrow-dark"><i></i>{E(c["proj_page"]["allWork"])}</p>
    <h1>{E(c["proj_page"]["allWork"])}</h1>
    <p>{E(c["proj_page"]["workLead"])}</p>
    <div class="grid-2 work-grid">{"".join(cards)}</div>
  </div></section>
</main>
<footer class="site-foot"><div class="wrap foot-inner"><span>© 2026 {E(c["hero"]["name"])}</span></div></footer>
</body>
</html>
'''


def write_project_pages():
    for lang in ("en", "ar"):
        base = ROOT / ("ar/work" if lang == "ar" else "work")
        base.mkdir(parents=True, exist_ok=True)
        for proj in PROJECTS:
            d = base / proj["slug"]
            d.mkdir(parents=True, exist_ok=True)
            (d / "index.html").write_text(render_project(lang, proj), encoding="utf-8")
        (base / "index.html").write_text(render_work_index(lang), encoding="utf-8")
    def pair(en, ar, pri):
        return ('  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority>'
                '<xhtml:link rel="alternate" hreflang="en" href="%s"/>'
                '<xhtml:link rel="alternate" hreflang="ar" href="%s"/>'
                '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/></url>\n'
                '  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority>'
                '<xhtml:link rel="alternate" hreflang="en" href="%s"/>'
                '<xhtml:link rel="alternate" hreflang="ar" href="%s"/>'
                '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/></url>\n'
                % (en, pri, en, ar, en, ar, pri, en, ar, en))

    urls = pair(BASE, BASE + "ar.html", "1.0")
    urls += pair(BASE + "work/", BASE + "ar/work/", "0.8")
    # Pages that are kept by hand rather than rendered from content/projects.py,
    # but are linked from the navigation and are live, so they belong in the map.
    for _slug, _pri in (("program-2027/", "0.9"), ("work/hermes/", "0.7")):
        urls += pair(BASE + _slug, BASE + "ar/" + _slug, _pri)
    for _p in PROJECTS:
        urls += pair(BASE + "work/" + _p["slug"] + "/", BASE + "ar/work/" + _p["slug"] + "/", "0.7")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n',
        encoding="utf-8")
    print("wrote project pages:", len(PROJECTS) * 2 + 2)

(ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n", encoding="utf-8")
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    '  <url><loc>' + BASE + '</loc><changefreq>monthly</changefreq><priority>1.0</priority>'
    '<xhtml:link rel="alternate" hreflang="en" href="' + BASE + '"/>'
    '<xhtml:link rel="alternate" hreflang="ar" href="' + BASE + 'ar.html"/>'
    '<xhtml:link rel="alternate" hreflang="x-default" href="' + BASE + '"/></url>\n'
    '  <url><loc>' + BASE + 'ar.html</loc><changefreq>monthly</changefreq><priority>0.9</priority>'
    '<xhtml:link rel="alternate" hreflang="en" href="' + BASE + '"/>'
    '<xhtml:link rel="alternate" hreflang="ar" href="' + BASE + 'ar.html"/>'
    '<xhtml:link rel="alternate" hreflang="x-default" href="' + BASE + '"/></url>\n'
    '</urlset>\n', encoding="utf-8")
(ROOT / "llms.txt").write_text(LLMS.replace("https://ahmedmokireldinonline.github.io/", BASE), encoding="utf-8")
# ---- service worker: generated, so the cache list and version can never drift ----
import hashlib

SHELL = [
    "/", "/ar.html", "/tokens.css", "/styles.css", "/app.js", "/manifest.json",
    "/assets/logo.svg", "/assets/portrait-860.webp", "/assets/portrait.jpg",
    "/assets/icon-192.png", "/assets/icon-512.png", "/assets/programs.json",
    "/assets/fonts/readex-pro-arabic.woff2", "/assets/fonts/readex-pro-latin.woff2",
]

SHELL_SALT = b"gate-2026-12-23"
_digest = hashlib.sha256()
_digest.update(SHELL_SALT)
for _path in SHELL:
    _f = ROOT / ("index.html" if _path == "/" else _path.lstrip("/"))
    if _f.exists():
        _digest.update(_f.read_bytes())
VERSION = _digest.hexdigest()[:10]

SW = """const CACHE = 'ahmed-site-%(version)s';
const SHELL = %(shell)s;

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE)
      .then((c) => Promise.all(SHELL.map((u) => c.add(u).catch(() => {}))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;

  // Pages: network first, so a new build is visible immediately.
  if (req.mode === 'navigate' || (req.headers.get('accept') || '').includes('text/html')) {
    e.respondWith(
      fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => caches.match(req).then((hit) => hit || caches.match('/')))
    );
    return;
  }

  // Media and range requests go straight to the network: caching a partial
  // response stalls playback, and the browser handles seeking itself.
  if (req.headers.has('range') || /\.(mp4|webm|m4a|mp3|wav)$/i.test(url.pathname)) return;

  // Assets: serve the cached copy, refresh it in the background.
  e.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req)
        .then((res) => {
          const copy = res.clone();
          caches.open(CACHE).then((c) => c.put(req, copy)).catch(() => {});
          return res;
        })
        .catch(() => hit);
      return hit || net;
    })
  );
});
""" % {"version": VERSION, "shell": "[" + ", ".join("'%s'" % p for p in SHELL) + "]"}

(ROOT / "sw.js").write_text(SW, encoding="utf-8")
print("wrote sw.js cache", VERSION)
write_project_pages()
print("wrote index.html", len(render("en")), "ar.html", len(render("ar")))


# ---- content-hashed asset names -------------------------------------------
# styles.css, app.js and tokens.css are written out under a content hash and
# every page points at the hashed name, so a browser or a service worker can
# never serve yesterday's file after a change. The plain files stay in the repo
# as the sources the build reads.
def version_assets():
    import hashlib as _h
    pairs = []
    stale = {}
    for src, stem, ext in (("tokens.css", "tokens", ".css"),
                           ("styles.css", "styles", ".css"),
                           ("app.js", "app", ".js")):
        data = (ROOT / src).read_bytes()
        tag = _h.sha256(data).hexdigest()[:8]
        out = "%s.%s%s" % (stem, tag, ext)
        (ROOT / out).write_bytes(data)
        pairs.append((src, out))
        for old in ROOT.glob("%s.*%s" % (stem, ext)):
            if old.name != out and old.name != src:
                print("stale asset to delete from the repo:", old.name)
                stale[old.name] = out
                old.unlink()
    return dict(pairs), stale


_ASSET_MAP, _STALE_MAP = version_assets()
_PAGES = [ROOT / "index.html", ROOT / "ar.html"]
for _base in ("work", "ar/work"):
    _d = ROOT / _base
    if _d.exists():
        _PAGES += sorted(_d.rglob("index.html"))
for _page in _PAGES:
    _html = _page.read_text(encoding="utf-8")
    for _src, _out in _ASSET_MAP.items():
        _html = _html.replace(_src, _out)
    # Pages that the build does not render itself (kept by hand, or left from an
    # older project list) still point at the previous hashed names; move them on
    # to the current ones so a CSS or JS change cannot break them.
    for _old, _new in _STALE_MAP.items():
        _html = _html.replace(_old, _new)
    _page.write_text(_html, encoding="utf-8")

# ---- build stamp ---------------------------------------------------------
# GitHub Pages serves HTML with a ten-minute cache, so a phone can keep an old
# page after a deploy. Every page carries this stamp, and app.js compares it
# with /version.json (fetched with no-store) and reloads once when they differ.
import hashlib as _hash
_stamp = _hash.sha256(((ROOT / "index.html").read_bytes() + (ROOT / "ar.html").read_bytes())).hexdigest()[:12]
for _page in _PAGES:
    _t = _page.read_text(encoding="utf-8")
    if 'name="build"' not in _t:
        _t = _t.replace("</title>", '</title>\n<meta name="build" content="%s">' % _stamp, 1)
        _page.write_text(_t, encoding="utf-8")
(ROOT / "version.json").write_text('{"build": "%s"}\n' % _stamp, encoding="utf-8")
print("build stamp:", _stamp)

_sw = ROOT / "sw.js"
_swt = _sw.read_text(encoding="utf-8")
for _src, _out in _ASSET_MAP.items():
    _swt = _swt.replace("/" + _src, "/" + _out)
_swt = _swt.replace("const CACHE = 'ahmed-site-", "const CACHE = 'ahmed-site-v2-")
_sw.write_text(_swt, encoding="utf-8")
print("hashed assets:", _ASSET_MAP)
