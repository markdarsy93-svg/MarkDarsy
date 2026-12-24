#!/usr/bin/env python3
"""Static site generator for palmjebelali-resale.com"""
import json, os, html, re
from urllib.parse import quote

SITE = "https://palmjebelali-resale.com"
OUT = os.path.join(os.path.dirname(__file__), "site")
PHONE = "+971 58 541 4999"
TEL = "+971585414999"
VCF = "/mark-darsy.vcf"
WA = "https://wa.me/971585414999"
VER = "29"
ADDRESS = "Regalia Tower, 1st Floor, Business Bay, Dubai, UAE"
MAPS = "https://www.google.com/maps/search/?api=1&query=Regalia+Tower+Business+Bay+Dubai"

def wa(text): return WA + "?text=" + quote(text)
def esc(s): return html.escape(s, quote=True)

OG = {  # image: (w,h)
    "palm-jebel-ali-villa.webp": (2000, 1296),
    "palm-jebel-ali-beach-villas.webp": (2000, 1296),
    "pja-beach-villas-evening.webp": (2200, 1133),
    "palm-jebel-ali-frond-villas.webp": (2000, 1157),
    "pja-aerial-progress-overview-v1.webp": (1313, 1591),
    "pja-fronds-masterplan.webp": (2200, 1133),
    "mark-darsy-authentic-advisor-v2.webp": (941, 1255),
    "pja-frond-e-crystal-springs-exterior-evening.webp": (1600, 898),
    "pja-frond-j-cyan-sky-beach-side.webp": (1400, 901),
}

NAV = [
    ("/dubai-property-atlas", "Property Atlas"),
    ("/beach-collection-resale", "Beach Collection"),
    ("/coral-collection-resale", "Coral Collection"),
    ("/palm-jebel-ali-fronds", "Fronds"),
    ("/palm-jebel-ali-position-guide", "Position Guide"),
    ("/sell-your-palm-jebel-ali-villa", "Sell"),
]

WA_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.5-4.1A8 8 0 1 1 20 11.5Z"/><path d="M9 9.5c.3 2.2 2.3 4.2 4.5 4.5l1-1.2 2 .9c-.2 1-1.2 1.8-2.3 1.7-3.5-.4-6.2-3.1-6.6-6.6-.1-1.1.7-2.1 1.7-2.3l.9 2-1.2 1Z" fill="currentColor" stroke="none"/></svg>'

UPDATED = "2026-11-22"
UPDATED_TXT = "22 November 2026"
EMAIL = "mark@palmjebelali-resale.com"
INSTAGRAM = "https://www.instagram.com/markdarsy_therealtor/"
YOUTUBE = "https://www.youtube.com/@MarkDarsy_TheRealtor"
INDEXNOW_KEY = "6f1d2c8a4b7e4f0e9a3d5c1b8e2f7a64"
BRN = "52456"  # Mark Darsy's RERA broker registration number (public on his Instagram/LinkedIn)
GA4_ID = "G-NTDK9JD9R6"  # set to the G-XXXXXXX measurement ID to switch on Google Analytics and lead tracking

ORG_ID, MARK_ID, SITE_ID, PJA_ID = SITE + "/#business", SITE + "/#mark-darsy", SITE + "/#website", SITE + "/#palm-jebel-ali"
CREDS = ["AED 200M+ in Palm Jebel Ali transactions advised on",
         "direct acquisitions purchased from the developer, Nakheel",
         "VIP access to selected developer stock and releases"]
BASE_LD = [
    {"@type": "RealEstateAgent", "@id": ORG_ID, "name": "Palm Jebel Ali Resale · Mark Darsy",
     "alternateName": ["Palm Jebel Ali Resale", "Mark Darsy"], "url": SITE + "/",
     "description": "Independent Palm Jebel Ali resale villa advisory by Mark Darsy: Beach and Coral Collection villas compared by frond, orientation, plot, outlook and remaining developer payments.",
     "image": SITE + "/images/mark-darsy-authentic-advisor-v2.webp", "logo": SITE + "/favicon.svg",
     "telephone": TEL, "email": EMAIL, "founder": {"@id": MARK_ID}, "employee": {"@id": MARK_ID},
     "areaServed": {"@id": PJA_ID},
     "address": {"@type": "PostalAddress", "streetAddress": "Regalia Tower, 1st Floor", "addressLocality": "Business Bay, Dubai", "addressRegion": "Dubai", "addressCountry": "AE"},
     "hasMap": MAPS, "sameAs": [INSTAGRAM, YOUTUBE],
     "contactPoint": {"@type": "ContactPoint", "telephone": TEL, "email": EMAIL, "contactType": "sales", "areaServed": "AE", "availableLanguage": ["English"]},
     "knowsAbout": ["Palm Jebel Ali", "Palm Jebel Ali resale villas", "Beach Collection villas", "Coral Collection villas", "Off-plan villa resale in Dubai", "Nakheel developer payment plans", "Dubai property transfer and NOC process"]},
    {"@type": "Person", "@id": MARK_ID, "name": "Mark Darsy", "jobTitle": "Palm Jebel Ali resale specialist",
     "url": SITE + "/about-mark-darsy", "image": SITE + "/images/mark-darsy-authentic-advisor-v2.webp",
     "telephone": TEL, "email": EMAIL, "worksFor": {"@id": ORG_ID}, "workLocation": {"@type": "Place", "name": "Regalia Tower, Business Bay, Dubai"},
     "description": "Dubai-based property adviser specialising in Palm Jebel Ali resale villas. " + "; ".join(CREDS) + ".",
     "knowsAbout": ["Palm Jebel Ali", "Palm Jebel Ali fronds", "Off-plan resale", "Nakheel"], "sameAs": [INSTAGRAM, YOUTUBE],
     "identifier": {"@type": "PropertyValue", "propertyID": "RERA BRN", "value": BRN},
     "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                       "name": "Dubai real estate broker registration (BRN " + BRN + ")",
                       "recognizedBy": {"@type": "GovernmentOrganization", "name": "Dubai Land Department (RERA)"}}},
    {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/", "name": "Palm Jebel Ali Resale", "alternateName": "palmjebelali-resale.com",
     "publisher": {"@id": ORG_ID}, "inLanguage": "en"},
    {"@type": "Place", "@id": PJA_ID, "name": "Palm Jebel Ali", "description": "Nakheel's palm-shaped island development off Jebel Ali, Dubai, with Beach and Coral Collection villas on its fronds.",
     "containedInPlace": {"@type": "City", "name": "Dubai", "containedInPlace": {"@type": "Country", "name": "United Arab Emirates"}},
     "sameAs": ["https://en.wikipedia.org/wiki/Palm_Jebel_Ali"]},
]

def strip_tags(h): return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", h))).strip()

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in items]}

def faq_html(items, title="Questions buyers and owners ask.", eyebrow="Palm Jebel Ali FAQ", cream=False, sid="faq"):
    qs = "".join(f'<details class="faq-q"><summary><h3>{q}</h3></summary><div class="faq-a"><p>{a}</p></div></details>' for q, a in items)
    return f'''<section{' class="sec-cream"' if cream else ""} id="{sid}"><div class="wrap narrow">
 <div class="sec-head reveal"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
 <div class="faq reveal">{qs}</div>
 <p class="note">Answers reflect the information on this website as of {UPDATED_TXT}. Prices, availability and official requirements change, so confirm them for the specific villa.</p>
</div></section>'''

def ga4():
    if not GA4_ID: return ""
    return (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>'
            f"<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA4_ID}');</script>\n")

def head(path, title, desc, img, home=False, ld=None):
    w, h = OG[img]
    url = SITE + (path if path != "/" else "/")
    t = esc(title); dsc = esc(desc)
    pre = '<link rel="preload" href="/images/palm-jebel-ali-villa.webp" as="image" fetchpriority="high">' if home else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="base-uri 'self'; object-src 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{t}</title>
<meta name="description" content="{dsc}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="author" content="Mark Darsy">
<meta name="google-site-verification" content="-I0PbMD4SNFIRL4BDhtfClWEZtkG6LBB8nvtbyLs258">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#FBF8F2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Palm Jebel Ali Resale">
<meta property="og:locale" content="en_AE">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{dsc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/{img}">
<meta property="og:image:type" content="image/webp">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{dsc}">
<meta name="twitter:image" content="{SITE}/images/{img}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" title="Site summary for AI assistants" href="/llms.txt">
<link rel="preload" href="/fonts/cormorant-garamond-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="/assets/site.css?v={VER}">
{ga4()}<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld or BASE_LD}, ensure_ascii=False)}</script>
</head>'''

def header(path, home=False):
    links = "".join(
        f'<a href="{h}"{" aria-current=page" if h == path else ""}>{n}</a>' for h, n in NAV)
    cls = "hdr home" if home else "hdr"
    return f'''<body>
<a class="sr" href="#main">Skip to content</a>
<header class="{cls}">
 <div class="wrap hdr-in">
  <a class="brand" href="/" aria-label="Mark Darsy, Palm Jebel Ali Resale, home"><span class="mono">MD</span><span><b>Mark Darsy</b><small>Palm Jebel Ali Resale</small></span></a>
  <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="/#contact">Request shortlist</a></nav>
 </div>
</header>
<main id="main">'''

def footer(extra=""):
    return f'''</main>
<footer class="ftr">
 <div class="wrap">
  <div class="ftr-grid">
   <div>
    <a class="brand" href="/"><span class="mono">MD</span><span><b>Mark Darsy</b><small>Palm Jebel Ali resale specialist</small></span></a>
    <p style="margin-top:22px">Broker registration (BRN) {BRN}<br>{ADDRESS}<br><a href="{MAPS}" target="_blank" rel="noopener">Get directions</a></p>
    <p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:mark@palmjebelali-resale.com">mark@palmjebelali-resale.com</a><br><a href="{WA}" target="_blank" rel="noopener">WhatsApp Mark</a><br><a href="{INSTAGRAM}" target="_blank" rel="noopener me">Instagram</a><br><a href="{YOUTUBE}" target="_blank" rel="noopener me">YouTube</a><br><a href="{VCF}" download>Save contact to your phone</a></p>
   </div>
   <nav aria-label="Villas"><a href="/dubai-property-atlas">Property Atlas</a><a href="/palm-jebel-ali-beachfront-villas">Beachfront villas &amp; mansions</a><a href="/palm-jebel-ali-3d-map">3D map</a><a href="/palm-jebel-ali-master-plan">Master plan</a><a href="/palm-jebel-ali-construction-update">Construction update</a><a href="/palm-jebel-ali-fronds">Frond by frond</a><a href="/beach-collection-resale">Beach Villas</a><a href="/coral-collection-resale">Coral Villas</a><a href="/palm-jebel-ali-brochure-floor-plans">Brochure &amp; floor plans</a><a href="/palm-jebel-ali-position-guide">Position Guide</a><a href="/palm-jebel-ali-villa-prices">Villa prices</a></nav>
   <nav aria-label="Services"><a href="/sell-your-palm-jebel-ali-villa">Sell a Villa</a><a href="/palm-jebel-ali-resale-guide">Buyer Guide</a><a href="/palm-jebel-ali-vs-palm-jumeirah">Palm Jebel Ali vs Palm Jumeirah</a><a href="/dubai-prime-villa-market-report">Prime villa market report</a><a href="/nakheel-palm-jebel-ali">Nakheel Palm Jebel Ali</a><a href="/about-mark-darsy">About Mark Darsy</a><a href="/#contact">Request a shortlist</a><a href="/privacy">Privacy</a></nav>
  </div>
  <p class="disc">Independent broker marketing. Availability, specifications, payment obligations and market figures must be verified against the selected property's documents before any decision. Sales figure based on Mark Darsy's transaction records. Villa and lifestyle images are developer conceptual imagery, not a specific resale villa; aerial photographs supplied by Mark Darsy. Drive times, construction and planned figures as published by <a href="https://www.nakheel.com/en/media-centre/press-releases/news-detail/2026/08/20/nakheel-unveils-limited-collection-of-44-beachfront-villas-on-palm-jebel-ali-s-frond-f" target="_blank" rel="noopener">Nakheel, 20 August 2026</a>, subject to change. Palm Jebel Ali and Nakheel names, trademarks and project imagery remain their owners' property.</p>
  <p class="disc" style="border:0;padding-top:0">© 2026 Mark Darsy</p>
 </div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp Mark">{WA_ICON}</a>
<nav class="cbar" aria-label="Contact Mark"><a class="btn btn-line" href="tel:{TEL}">Call Mark</a><a class="btn btn-gold" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></nav>
{extra}
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
'''

def img(name, alt, eager=False, cls=""):
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="eager"'
    return f'<img src="/images/{name}" alt="{esc(alt)}" {load}{(" class=" + cls) if cls else ""}>'

def page(path, title, desc, ogimg, body, home=False, extra="", faq=None, ld=None, crumb=None, ptype="WebPage", faq_cream=None, parent=None):
    url = SITE + path
    crumbs = [("/", "Home")] + ([parent] if parent else []) + ([(path, crumb)] if path != "/" else [])
    wp = {"@type": ptype, "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en",
          "isPartOf": {"@id": SITE_ID}, "about": {"@id": PJA_ID}, "author": {"@id": MARK_ID}, "publisher": {"@id": ORG_ID},
          "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/images/{ogimg}"}, "dateModified": UPDATED,
          "breadcrumb": {"@id": url + "#breadcrumb"}}
    if ptype == "ProfilePage": wp["mainEntity"] = {"@id": MARK_ID}
    bc = {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + h} for i, (h, n) in enumerate(crumbs, 1)]}
    graph = BASE_LD + [wp, bc] + ([faq_ld(faq)] if faq else []) + (ld or [])
    if faq:
        fh = faq_html(faq, cream=(not home) if faq_cream is None else faq_cream)
        body = body.replace("<!--FAQ-->", fh) if "<!--FAQ-->" in body else body + fh
    return head(path, title, desc, ogimg, home, graph) + "\n" + header(path, home) + body + footer(extra)

def _wa_rows(html):
    """Pre-filled WhatsApp button on every row of a price/listing table (Mark 10 Dec)."""
    import re as _re
    from urllib.parse import quote as _q
    def strip(x): return _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", x)).replace("&amp;", "&").strip()
    def one(m):
        t = m.group(0)
        head = _re.search(r"<thead>(.*?)</thead>", t, _re.S)
        if not head or "wa-row" in t or not _re.search(r"[Pp]rice|[Aa]sking", head.group(1)): return t
        heads = [strip(x) for x in _re.findall(r"<th[^>]*>(.*?)</th>", head.group(1), _re.S)]
        t = t.replace("</tr></thead>", '<th class="wa-th"><span class="sr">WhatsApp</span></th></tr></thead>', 1)
        def row(r):
            cells = [strip(c) for c in _re.findall(r"<td[^>]*>(.*?)</td>", r.group(1), _re.S)]
            if not any(cells): return r.group(0)
            parts = []
            for i, c in enumerate(cells):
                h = heads[i] if i < len(heads) else ""
                if not c or c in ("–", "-", "To confirm") or _re.search(r"sq ft|Listings|Change|What it means", h) and "Area" not in h: continue
                parts.append(c if i == 0 or not h else f"{h.lower()} {c}")
            msg = "Hi Mark, I saw this on your site: " + ", ".join(parts[:5]) + ". Please send me the current options."
            return r.group(0)[:-5] + f'<td class="wa-cell"><a class="wa-row" href="{WA}?text={_q(msg)}" aria-label="WhatsApp Mark about this row">WhatsApp</a></td></tr>'
        body = _re.search(r"<tbody[^>]*>(.*?)</tbody>", t, _re.S)
        if not body: return t
        nb = _re.sub(r"<tr>(.*?)</tr>", row, body.group(1), flags=_re.S)
        return t.replace(body.group(1), nb, 1)
    return _re.sub(r"<table(?![^>]*\bcmp\b)[^>]*>.*?</table>", one, html, flags=_re.S)

def write(route, content):
    content = _wa_rows(content)
    d = OUT if route == "/" else os.path.join(OUT, route.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)

def opts(items, selected=None):
    return "".join(f'<option{" selected" if i == selected else ""}>{esc(i)}</option>' for i in items)

FRONDS = ["Frond " + c for c in "ABCDEFGHIJKLMNOP"]

def field(label, inner, full=False):
    return f'<div class="field{" full" if full else ""}"><label>{label}</label>{inner}</div>'

def sel(name, items, selected=None):
    return f'<select name="{name}">{opts(items, selected)}</select>'

def cta_band(title, text, msg, btn="Continue on WhatsApp", dark=True):
    return f'''<section class="{"sec-dark" if dark else "sec-cream"}"><div class="wrap narrow center reveal">
<span class="eyebrow">Private advisory</span><h2>{title}</h2><p class="lead" style="margin:0 auto">{text}</p>
<div class="btns" style="justify-content:center"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">{btn}</a></div></div></section>'''

def steps(items, h="h2"):
    out = ['<div class="steps">']
    for i, it in enumerate(items, 1):
        t, ptxt = it[0], it[1]
        ul = it[2] if len(it) > 2 else None
        ex = '<span class="ex">Illustrative comparison — not a live listing or completed transaction</span>' if t.startswith("Example") else ""
        lis = ("<ul>" + "".join(f"<li>{x}</li>" for x in ul) + "</ul>") if ul else ""
        out.append(f'<div class="step reveal"><span class="num">{i:02d}</span><div><{h}>{t}</{h}>{ex}<p>{ptxt}</p>{lis}</div></div>')
    out.append("</div>")
    return "".join(out)

def continue_links(links):
    a = "".join(f'<a class="btn btn-line" href="{h}">{t}</a>' for h, t in links)
    return f'<section style="padding-top:0"><div class="wrap"><span class="eyebrow">Continue your comparison</span><div class="btns" style="margin-top:0">{a}</div></div></section>'

# ---------------------------------------------------------------- data
LISTINGS = [
    # id, frond, beds, title, price, area_label, area, plot, orientation
    # advertised asking prices; availability unconfirmed (last checked 22 Nov 2026)
    ("n", "N", 6, "Six-bedroom sunset-facing villa", 18_000_000, "Advertised BUA", 7727, "7,429 sq ft", "Sunset"),
    ("c", "C", 6, "Bluejay · high-number position", 23_750_000, "Built-up area", 8293, "7,374.46 sq ft", "Sunrise"),
    ("p1", "P", 6, "Blue Horizon · six-bedroom villa", 25_000_000, "Built-up area", 7316, "7,390.72 sq ft", "To confirm"),
    ("l1", "L", 6, "Six-bedroom beach villa", 23_500_000, "Advertised area", 7373, "To confirm", "To confirm"),
    ("b2", "B", 6, "Six-bedroom contemporary villa", 18_600_000, "Advertised area", 7562, "To confirm", "To confirm"),
    ("c2", "C", 6, "Coral Dune · high-number position", 50_000_000, "Built-up area", None, "20,775 sq ft (advertised)", "Sunset"),
    ("d1", "D", 6, "Six-bedroom villa · high number", 20_000_000, "Built-up area", 8315, "7,589 sq ft", "Sunset"),
    ("a1", "A", 6, "Six-bedroom villa · sunset outlook", 25_000_000, "Advertised area", 7641, "To confirm", "Sunset"),
    ("e1", "E", 5, "Five-bedroom beach villa", 23_000_000, "Advertised area", 7565, "To confirm", "To confirm"),
    ("d2", "D", 5, "Five-bedroom beach villa", 21_990_000, "Advertised area", 7379, "To confirm", "To confirm"),
    ("k4", "K", 5, "Five-bedroom villa · high number", 18_500_000, "Built-up area", 7316, "7,376 sq ft", "To confirm"),
    ("o2", "O", 5, "Five-bedroom beach villa", 21_799_999, "Built-up area", 7883, "7,562 sq ft", "To confirm"),
    ("o3", "O", 7, "Seven-bedroom Coral villa · high number", 32_500_000, "Built-up area", 12155, "13,086 sq ft", "To confirm"),
    ("m3", "M", 7, "Seven-bedroom Coral villa · sunset outlook", 40_000_000, "Built-up area", 11222, "13,465 sq ft", "Sunset"),
    ("f2", "F", 6, "Bluejay · six-bedroom villa with lift", 23_329_000, "Built-up area", 8293, "To confirm", "To confirm"),
    # added 22 Nov 2026
    ("b3", "B", 5, "Baia Luna · mid-high number", 24_500_000, "Built-up area", 8205, "7,562 sq ft", "To confirm"),
    ("l4", "L", 7, "Coral Living · seven-bedroom beachfront villa", 34_000_000, "Built-up area", 11222, "13,423 sq ft", "To confirm"),
    ("m5", "M", 5, "Azure Blue · five-bedroom villa", 26_000_000, "Built-up area", 8434, "7,589 sq ft", "To confirm"),
    # Mark's own listing, added 27 Nov 2026 (landing page /palm-jebel-ali-frond-e-beach-villa)
    ("e0", "E", 5, "Crystal Springs · five bedrooms + family room", 19_699_000, "Built-up area", 8465, "7,563 sq ft", "To confirm"),
]
PSF = [round(l[4] / l[6]) for l in LISTINGS if l[6]]
PSF_MIN, PSF_MAX = min(PSF), max(PSF)
PRICE_MIN, PRICE_MAX = min(l[4] for l in LISTINGS), max(l[4] for l in LISTINGS)

BEACH = [("Blue Horizon", "7,307.73"), ("Pacific Breeze", "7,676.93"), ("Cyan Sky", "7,722.35"),
         ("Bluejay", "8,293.27"), ("Ocean Whisper", "8,314.91")]
BEACH_MORE = [("Cobalt", "approx. 7,800 sq ft · pending confirmation"), ("Baia Luna", None), ("Crystal Springs", "8,465.06"),
              ("Wave Crest", None), ("Indigo Ocean", None)]
ARCH = {"Cyan Sky": "NAGA Architects", "Wave Crest": "LW Design Group", "Ocean Whisper": "SAOTA", "Bluejay": "SAOTA", "Coral Dune": "NAGA Architects", "Sunset Mirage": "NAGA Architects", "Amber Reef": "SAOTA", "Red Aurora": "SAOTA", "Redwood": "LW Design Group", "Porcelain Roses": "LOCI Architecture"}
def arch(n): return f'<span class="small">Architect: {ARCH[n]}</span>' if n in ARCH else ''
CORAL_MORE = ["Red Aurora", "Redwood", "Porcelain Roses", "Amber Reef"]


FEATURED = [("n", "palm-jebel-ali-frond-villas.webp"), ("c", "pja-beach-villas-frontage.webp"), ("o3", "pja-beach-villas-evening.webp")]
def featured():
    out = ""
    by = {l[0]: l for l in LISTINGS}
    for lid, im in FEATURED:
        _, fr, beds, title, price, alab, area, plot, ori = by[lid]
        msg = f"Hello Mark, please confirm availability, price and remaining developer payments for this Palm Jebel Ali villa:\nFrond {fr} · {title} · {beds} bedrooms · AED {price:,}"
        out += f'''<a class="fv reveal" href="{wa(msg)}" target="_blank" rel="noopener"><div class="ph">{img(im, f"Developer imagery of the Palm Jebel Ali collection, shown for a Frond {fr} {beds}-bedroom villa")}<span class="fv-tag">Frond {fr} · {beds} bedrooms</span></div>
 <div class="fv-body"><h3>{esc(title)}</h3><div class="price">AED {price:,}</div>
 <div class="fv-spec"><span>{f"{area:,} sq ft" if area else "Area to confirm"}</span><span>{"Plot " + plot if plot != "To confirm" else "Plot to confirm"}</span><span>{ori if ori != "To confirm" else "Orientation to confirm"}</span></div>
 <span class="link">Ask Mark about this villa</span></div></a>'''
    return out
SQM = 10.7639
# name, collection, bedrooms, BUA sq ft, ground/first/second floor sq ft, release, source
DESIGNS = [
    ("Blue Horizon", "Beach", "6", 7316.01, (2225.33, 2633.28, 1250.55), "Launch 1", "Nakheel brochure (rev 19); 7,307.73 sq ft in the latest release"),
    ("Pacific Breeze", "Beach", "6", 7676.93, None, "Latest release", "Frond F brochure"),
    ("Cyan Sky", "Beach", "6", 7722.35, None, "Latest release", "Frond F brochure"),
    ("Sapphire", "Beach", "6", 7727.63, (2873.32, 2513.27, 1124.40), "Launch 1", "Nakheel brochure (rev 21)"),
    ("Tropical Mist", "Beach", "6", 7798.45, (2683.87, 2612.62, 1249.37), "Launch 1", "Nakheel brochure (rev 20)"),
    ("Acquamarina", "Beach", "6", 7875.74, (2640.39, 2469.24, 1227.09), "Launch 1", "Nakheel brochure (rev 20)"),
    ("Indigo Ocean", "Beach", "5", 7882.63, (2666.65, 2444.81, 1236.24), "Launch 1", "Nakheel brochure (rev 20)"),
    ("Mediterranean", "Beach", "5 + family", 8165.61, (2577.63, 2557.07, 1464.65), "Launch 1", "Nakheel brochure (rev 18)"),
    ("Bluejay", "Beach", "6", 8293.27, None, "Latest release", "Frond F brochure"),
    ("Ocean Whisper", "Beach", "6", 8314.91, None, "Latest release", "Frond F brochure"),
    ("Provence", "Beach", "5 + family", 8321.90, (2808.95, 2546.10, 1433.32), "Launch 1", "Nakheel brochure (rev 19)"),
    ("Azure Blue", "Beach", "5", 8434.38, (2778.60, 2655.13, 1652.80), "Launch 1", "Nakheel brochure (rev 20)"),
    ("Cobalt", "Beach", "–", None, None, "Latest release", "Approx. 7,800 sq ft, pending confirmation"),
    ("Baia Luna", "Beach", "–", None, None, "Latest release", "Area to confirm"),
    ("Crystal Springs", "Beach", "5 + family", 8465.06, (2488.94, 2541.36, 1380.36), "Latest release", "Nakheel floor plan (Type O): incl. 499 + 1,069 sq ft terraces and 486 sq ft garage"),
    ("Wave Crest", "Beach", "–", None, None, "Latest release", "Area to confirm"),
    ("Coral Living", "Coral", "7", 11222.02, None, "Coral launch", "Nakheel brochure (rev 23)"),
    ("Cranberry Sky", "Coral", "7", 11447.85, (3422.39, 4072.31, 1672.93), "Coral launch", "Nakheel brochure (rev 22)"),
    ("Porcelain Roses", "Coral", "7", 11530.73, (4126.02, 3729.26, 1735.03), "Coral launch", "Nakheel brochure (rev 23)"),
    ("Red Aurora", "Coral", "7", 11631.91, (4202.23, 3845.51, 1628.47), "Coral launch", "Nakheel brochure (rev 23)"),
    ("Coral Dune", "Coral", "6", 11635.14, None, "Latest release", "Frond F brochure"),
    ("Sunset Mirage", "Coral", "6", 11701.12, None, "Latest release", "Frond F brochure"),
    ("Hibiscus", "Coral", "7", 12007.46, (3801.92, 3741.97, 1699.94), "Coral launch", "Nakheel brochure (rev 28)"),
    ("Terracotta", "Coral", "7", 12140.51, (3784.38, 3934.64, 1943.32), "Coral launch", "Nakheel brochure (rev 23)"),
    ("Ruby Sunset", "Coral", "7", 12155.47, (4105.14, 3903.53, 1796.50), "Coral launch", "Nakheel brochure (rev 21)"),
    ("Redwood", "Coral", "7", 12165.37, (3700.42, 4023.76, 2253.96), "Coral launch", "Nakheel brochure (rev 23)"),
    ("Amber Reef", "Coral", "–", None, None, "Latest release", "Area to confirm"),
]
def slug(s): return s.lower().replace(" ", "-")

def listing_design(l):
    """Design named in the advert title, or an exact brochure-area match with the same bedroom count."""
    title, beds, area = l[3], l[2], l[6]
    for d in DESIGNS:
        if d[0].lower().replace(" ", "") in title.lower().replace(" ", ""):
            return d[0], "named"
    if area:
        for d in DESIGNS:
            if d[3] and abs(d[3] - area) <= 1.0 and d[2].split()[0] == str(beds):
                return d[0], "match"
    return None, None

def design_listings(name):
    return [l for l in LISTINGS if listing_design(l)[0] == name]

def design_table(coll):
    rows = ""
    for name, c, beds, bua, floors, rel, src in DESIGNS:
        if c != coll: continue
        n_list = len(design_listings(name))
        listed = f'<a href="/dubai-property-atlas#listings">{n_list}</a>' if n_list else "–"
        bua_txt = f"{bua:,.2f}" if bua else "To confirm"
        sqm_txt = f"{bua/SQM:,.1f}" if bua else "–"
        fl = " / ".join(f"{x:,.0f}" for x in floors) if floors else "–"
        rows += (f'<tr id="{slug(name)}"><td data-v="{esc(name)}"><b>{name}</b><span class="small" style="display:block">{esc(src)}</span></td>'
                 f'<td data-v="{beds[0] if beds[0].isdigit() else 0}">{beds}</td><td data-v="{bua or 0}">{bua_txt}</td><td data-v="{bua or 0}">{sqm_txt}</td>'
                 f'<td>{fl}</td><td data-v="{ARCH.get(name, "")}">{ARCH.get(name, "–")}</td><td data-v="{rel}">{rel}</td><td data-v="{n_list}">{listed}</td></tr>')
    return f'''<div class="table-wrap reveal"><table class="sortable design-table">
<thead><tr><th>Design</th><th>Beds</th><th>Built-up sq ft</th><th>sq m</th><th>Ground / First / Second (sq ft)</th><th>Architect</th><th>Release</th><th>Listed now</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="small" style="margin-top:12px">Tap a column heading to sort. Every brochure design shown is ground plus two floors with a lift, private pool, roof lounge and terrace, maid's and driver's rooms and a covered tandem garage. "Listed now" counts current advertised villas whose advert names the design or whose stated area matches the brochure exactly.</p>'''

# ---------------------------------------------------------------- SECTION LOOPS
# Short silent loops cut from the official DHRE broker toolkit films (Beach + Coral Collection).
def loop(name, label, cls="loop"):
    return (f'<video class="{cls}" muted loop playsinline preload="none" poster="/videos/loops/{name}.webp" '
            + (f'aria-label="{label}" ' if label else 'aria-hidden="true" tabindex="-1" ') + 'data-inview>'
            + f'<source src="/videos/loops/{name}.mp4" type="video/mp4"></video>')

# ---------------------------------------------------------------- HOME
def home():
    body = f'''
<section class="hero" aria-label="Palm Jebel Ali resale villas">
 <img class="poster" src="/images/palm-jebel-ali-villa.webp" alt="Palm Jebel Ali beachfront villa, developer imagery">
 <video autoplay muted loop playsinline preload="auto" poster="/images/palm-jebel-ali-villa.webp" aria-hidden="true" tabindex="-1">
  <source src="/videos/coral-dune-hero.mp4" type="video/mp4">
 </video>
 <div class="wrap">
  <span class="eyebrow">Beach &amp; Coral Collection</span>
  <h1>Palm Jebel Ali.<em>Resale villas.</em></h1>
  <p>Palm Jebel Ali resale villas, selected for position and value.</p>
  <div class="btns"><a class="btn btn-gold" href="/dubai-property-atlas">Browse villa listings</a><a class="btn btn-light" href="/sell-your-palm-jebel-ali-villa">Sell your villa</a></div>
 </div>
</section>

<section id="advisor"><div class="wrap intro">
 <figure class="portrait reveal">{img("mark-darsy-authentic-advisor-v2.webp", "Mark Darsy, Palm Jebel Ali resale specialist")}<figcaption>Mark Darsy · Dubai</figcaption></figure>
 <div class="reveal">
  <span class="eyebrow">The service</span>
  <h2>Up to three options, <em>compared properly.</em></h2>
  <p class="lead">The shortlist is the service. You receive current pricing, frond position, orientation, plot relationship and the seller's remaining developer payments for the villas that genuinely match your brief — nothing more, nothing generic.</p>
  <div class="stats">
   <div><b>AED 200M+</b><span>Palm Jebel Ali sales advised on</span></div>
   <div><b>Direct</b><span>Acquisitions purchased directly from Nakheel</span></div>
   <div><b>VIP</b><span>Access to selected developer stock and releases</span></div>
  </div>
  <div class="btns"><a class="btn" href="#contact">Request your shortlist</a><a class="btn btn-line" href="{wa("Hello Mark, I would like to discuss Palm Jebel Ali resale villas.")}" target="_blank" rel="noopener">WhatsApp Mark</a><a class="link" href="/about-mark-darsy" style="align-self:center">About Mark</a></div>
 </div>
</div></section>

<section class="sec-cream featured"><div class="wrap">
 <div class="sec-head row reveal"><div><span class="eyebrow">Selected resale villas</span><h2>Three to <em>start with.</em></h2></div><a class="link" href="/dubai-property-atlas">View all {len(LISTINGS)} listings</a></div>
 <div class="feat">{featured()}</div>
 <p class="small feat-note">Collection imagery shown. Villa-specific plans and photographs are shared on request.</p>
</div></section>

<section class="map3d-home"><div class="wrap">
 <div class="sec-head row reveal"><div><span class="eyebrow">Palm Jebel Ali in 3D</span><h2>Fly over it. <em>Tap a frond.</em></h2></div><a class="link" href="{MAP3D}">Open the full 3D map</a></div>
 {map3d_box()}
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">What decides value</span><h2>Position before floor plan.</h2>
 <p class="lead">Two villas of the same design can differ sharply in privacy, outlook and resale appeal. Every option is compared on the same four checks.</p></div>
 <div class="g4 checks">
  <div class="card reveal"><span class="num">A</span><h3>Frond &amp; side</h3><p>Frond letter, sunrise or sunset side, distance from the spine and proximity to the tip.</p></div>
  <div class="card reveal"><span class="num">B</span><h3>Outlook &amp; privacy</h3><p>Orientation, water perspective, neighbouring plots and the long-term view corridor.</p></div>
  <div class="card reveal"><span class="num">C</span><h3>Villa &amp; plot</h3><p>Design, internal layout, plot relationship, frontage and practical family use.</p></div>
  <div class="card reveal"><span class="num">D</span><h3>Payment position</h3><p>Amount paid, outstanding developer balance, instalment dates and transfer requirements.</p></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-position-guide">Open the Position Guide</a><a class="link" href="/palm-jebel-ali-resale-guide" style="align-self:center">Market snapshot &amp; Golden Visa</a></div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">The collections</span><h2>Two villa collections. <em>One shoreline.</em></h2></div>
 <div class="coll">
  <a class="reveal" href="/beach-collection-resale"><div class="ph">{loop("loop-beach-villa", "Beach Collection villa on the sand at Palm Jebel Ali, official developer film")}</div><div class="body"><span class="tag">Beach Collection</span><h3>Beach Villas</h3><div class="meta"><span>5–6 bedrooms</span><span>approx. 7,300–8,500 sq ft</span><span>10 designs</span></div><span class="link">Compare Beach designs</span></div></a>
  <a class="reveal" href="/coral-collection-resale"><div class="ph">{loop("loop-coral-villa", "Coral Collection villa at sunset on Palm Jebel Ali, official developer film")}</div><div class="body"><span class="tag">Coral Collection</span><h3>Coral Villas</h3><div class="meta"><span>6–7 bedrooms</span><span>approx. 11,500–12,500 sq ft</span><span>6 designs</span></div><span class="link">Compare Coral designs</span></div></a>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Project progress</span><h2>From masterplan to <em>waterfront reality.</em></h2>
 <p class="lead">Real aerial views of Palm Jebel Ali taking shape. Nakheel states that a phased handover of the first villas is scheduled to begin in late 2026 and continue through 2027.</p></div>
 <div class="aerials">
  <figure class="reveal"><div class="ph">{img("pja-aerial-progress-overview-v2.webp", "Aerial overview of Palm Jebel Ali fronds and surrounding water")}</div><figcaption><b>The complete palm</b><span class="small">Fronds and emerging waterfront neighbourhoods.</span></figcaption></figure>
  <figure class="reveal"><div class="ph">{img("pja-aerial-progress-fronds-v2.webp", "Closer aerial view of villa rows along Palm Jebel Ali fronds")}</div><figcaption><b>Waterfront rows emerging</b><span class="small">The scale and spacing of the villa fronds.</span></figcaption></figure>
 </div>
 <div class="facts-row reveal">
  <div><b>728</b><span>villas on Fronds K–P in internal and external finishing</span></div>
  <div><b>544</b><span>villas on Fronds A–F at various construction stages</span></div>
  <div><b>AED 13bn+</b><span>in construction and infrastructure contracts awarded</span></div>
 </div>
 <p class="note">Browse <a href="/palm-jebel-ali-beachfront-villas">beachfront villas and mansions for sale</a>, compare <a href="/palm-jebel-ali-vs-palm-jumeirah">Palm Jebel Ali vs Palm Jumeirah</a>, read about <a href="/nakheel-palm-jebel-ali">Nakheel</a> and the <a href="/palm-jebel-ali-construction-update">construction update and completion date</a>, explore the <a href="/palm-jebel-ali-master-plan">master plan</a> or go straight to a frond: {" · ".join(f'<a href="/palm-jebel-ali-fronds/frond-{x.lower()}">Frond {x}</a>' for x in FRONDS_ALL)}.</p>
</div></section>

<section class="sec-dark film-sec" id="film"><div class="wrap film">
 <div class="reveal">
  <span class="eyebrow">The film</span>
  <h2>Palm Jebel Ali, <em>from the air.</em></h2>
  <p class="lead">Sixteen seconds across the island: where the new palm sits beside Palm Jumeirah, the fronds seen from a helicopter, and villas rising on the water's edge.</p>
  <p class="small">Aerial footage and official Nakheel imagery. Silent, looping.</p>
  <div class="btns"><a class="btn btn-gold" href="/dubai-property-atlas">Browse villa listings</a><a class="btn btn-line" href="/palm-jebel-ali-fronds">Explore the fronds</a></div>
 </div>
 <figure class="film-frame reveal">
  <video muted loop playsinline preload="none" poster="/images/palm-jebel-ali-film-poster.webp" aria-label="Palm Jebel Ali aerial film: the island beside Palm Jumeirah, its fronds from the air and villas on the waterfront" data-inview>
   <source src="/videos/palm-jebel-ali-film.webm" type="video/webm">
   <source src="/videos/palm-jebel-ali-film.mp4" type="video/mp4">
  </video>
 </figure>
</div></section>

<section class="sec-cream"><div class="wrap loc">
 <div class="reveal"><div class="ph map">{img("pja-connectivity-map-v2.webp", "Developer location map showing Palm Jebel Ali in relation to Dubai landmarks and airports")}</div></div>
 <div class="reveal"><span class="eyebrow">Location</span><h2>Island privacy, within reach of the city.</h2>
  <div class="times"><div><span>Bluewaters Island</span><b>23 min</b></div><div><span>DWC Airport</span><b>25 min</b></div><div><span>Mall of the Emirates</span><b>27 min</b></div><div><span>Palm Jumeirah</span><b>28 min</b></div><div><span>Burj Al Arab</span><b>30 min</b></div><div><span>DXB Airport</span><b>40 min</b></div></div>
  <div class="facts"><div><b>7</b><span>islands planned</span></div><div><b>120 km</b><span>planned coastline</span></div><div><b>90+ km</b><span>planned beachfront</span></div></div>
 </div>
</div></section>

<section style="padding:0"><div class="strip">
 <div class="ph">{loop("loop-beach-pool", "Beach villa pool and garden from above")}</div>
 <div class="ph">{loop("loop-coral-pool", "Coral villa pool at sunset")}</div>
 <div class="ph">{loop("loop-beach-terrace", "Sunken lounge terrace opening onto the beach")}</div>
 <div class="ph">{loop("loop-coral-firepit", "Fire-pit terrace beside the water at dusk")}</div>
</div></section>

<section class="sec-dark sec-bgv">{loop("loop-coral-living", "", "bgv")}<div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">From brief to transfer</span><h2>A clear, protected transaction.</h2></div>
 <div class="process reveal">
  <div><span class="num">I</span><h3>Private consultation</h3><p>Position, budget, payment preference and non-negotiables.</p></div>
  <div><span class="num">II</span><h3>Curated shortlist</h3><p>Up to three suitable villas, including discreet stock when available.</p></div>
  <div><span class="num">III</span><h3>Evaluate &amp; view</h3><p>Documents, position and payment structure compared side by side.</p></div>
  <div><span class="num">IV</span><h3>Convey &amp; transfer</h3><p>NOC, document checks and trustee-office appointment coordinated to completion.</p></div>
 </div>
</div></section>

<section class="sec-cream"><div class="wrap g2" style="align-items:center">
 <div class="reveal"><span class="eyebrow">For owners</span><h2>Selling a Palm Jebel Ali villa?</h2></div>
 <div class="reveal"><p class="lead">A confidential resale review, property-specific positioning for serious buyers and coordinated support through transfer.</p><div class="btns"><a class="btn" href="/sell-your-palm-jebel-ali-villa">Request a confidential review</a></div></div>
</div></section>

<!--FAQ-->
<section id="contact"><div class="wrap contact">
 <div class="reveal"><span class="eyebrow">Your shortlist</span><h2>Build your private shortlist.</h2>
  <p class="lead">Three details are enough. WhatsApp opens with your brief — press Send to share it with Mark.</p>
  <div class="direct"><span class="small">Direct WhatsApp</span><a href="{WA}" target="_blank" rel="noopener">{PHONE}</a></div>
  <div class="direct"><span class="small">Email</span><p style="margin:6px 0 18px;font:500 22px/1.35 var(--serif)"><a href="mailto:mark@palmjebelali-resale.com" style="font:inherit;display:inline;margin:0">mark@palmjebelali-resale.com</a></p></div>
  <div class="direct"><span class="small">Office</span><p style="margin:6px 0 4px;font:500 22px/1.35 var(--serif)">Regalia Tower, 1st Floor<br>Business Bay, Dubai, UAE</p><a class="link" href="{MAPS}" target="_blank" rel="noopener" style="font:600 13px var(--sans);display:inline-block;margin:6px 0 0">Get directions</a></div>
  <div class="btns" style="margin-top:26px"><a class="btn btn-line" href="tel:{TEL}">Call Mark</a><a class="btn btn-gold" href="{VCF}" download>Save Mark's contact</a></div>
  <figure class="vqr"><img src="/images/mark-darsy-contact-qr.svg" alt="QR code with Mark Darsy's contact card" width="120" height="120"><figcaption class="small">On a computer? Scan with your phone camera to save Mark's number.</figcaption></figure>
 </div>
 <form class="form reveal" data-wa="Hello Mark, here is my Palm Jebel Ali brief:">
  {field("Your name", '<input name="name" autocomplete="name" required>')}
  {field("Phone number", '<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required><input name="_honey" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">')}
  {field("I am looking to", sel("goal", ["Buy a villa", "Sell my villa", "Evaluate an opportunity", "Invest"]), True)}
  <details class="more full"><summary>Add preferences <span>optional</span></summary><div class="form">
  {field("Collection", sel("coll", ["Beach or Coral — open", "Beach Collection", "Coral Collection"]))}
  {field("Preferred frond", sel("frond", ["Flexible"] + FRONDS + ["Not sure"]))}
  {field("Orientation", sel("ori", ["Flexible", "Sunrise", "Sunset", "Not sure"]))}
  {field("Bedrooms", sel("beds", ["Flexible", "5 bedrooms", "6 bedrooms", "7 bedrooms"]))}
  {field("Budget", sel("budget", ["To discuss", "Below AED 20M", "AED 20M–25M", "AED 25M–30M", "AED 30M–40M", "AED 40M–50M", "AED 50M+"]))}
  {field("Seller payment position", sel("paid", ["Flexible", "40% paid", "60% paid", "80% paid", "Not sure"]))}
  {field("Timing", sel("timing", ["Exploring options", "Within 1 month", "1–3 months", "3–6 months"]))}
  {field("Comments", '<textarea name="notes" placeholder="Anything else Mark should know"></textarea>', True)}
  </div></details>
  <div class="full"><button class="btn btn-gold" type="submit" style="width:100%">Prepare my WhatsApp brief</button></div>
 </form>
</div></section>
'''
    return page("/", "Palm Jebel Ali Resale Villas: Prices, Fronds & Listings | Mark Darsy",
                "Palm Jebel Ali resale villas compared by frond, orientation, plot, outlook and remaining developer payments. A private shortlist of up to three options with Mark Darsy.",
                "palm-jebel-ali-villa.webp", body, home=True, extra=MAP3D_JS, faq=faqs()["home"])

# ---------------------------------------------------------------- BEACH
def beach():
    cards = ""
    for i, (n, a) in enumerate(BEACH, 1):
        cards += f'<article class="design reveal" id="{n.lower().replace(" ", "-")}"><span class="num">{i:02d}</span><h3>{n}</h3><span class="small">6 bedrooms · Beach Collection</span>{arch(n)}<div class="area">{a} sq ft</div><span class="small">Indicative built-up area</span><a class="btn btn-line" href="{wa(f"Hello Mark, please send me current {n} resale opportunities on Palm Jebel Ali with price and payment position.")}" target="_blank" rel="noopener">Ask Mark about {n}</a></article>'
    more = ""
    for j, (n, a) in enumerate(BEACH_MORE, len(BEACH) + 1):
        area = f'<div class="area tbc">{a}</div>' if a else '<div class="area tbc">Area to confirm</div>'
        more += f'<article class="design reveal" id="{n.lower().replace(" ", "-")}"><span class="num">{j:02d}</span><h3>{n}</h3><span class="small">Beach Collection</span>{arch(n)}{area}<a class="btn btn-line" href="{wa(f"Hello Mark, please send me the {n} floor plan and any current resale opportunities.")}" target="_blank" rel="noopener">Ask Mark about {n}</a></article>'
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali · Beach Collection</span><h1>Beach villas selected beyond the floor plan.</h1>
  <p class="lead">Compare each opportunity by design, position, orientation, plot relationship and the seller's remaining payment obligations — not the floor plan alone.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, please send me a private shortlist of Palm Jebel Ali Beach Collection resale villas with current pricing and payment positions.")}" target="_blank" rel="noopener">Request current options</a><a class="btn btn-line" href="/dubai-property-atlas">See villa listings</a></div></div>
 <figure class="reveal">{img("palm-jebel-ali-beach-villas.webp", "Palm Jebel Ali Beach Collection villa facing the shoreline", eager=True)}</figure>
</div></section>

<section class="sec-cream" id="designs"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Design library</span><h2>Every Beach design, side by side.</h2>
 <p class="lead">Sixteen Beach designs from approx. 7,300 to 8,450 sq ft, with floor-by-floor areas from Nakheel's own brochures. Use it to check whether an advertised area actually matches the design claimed.</p></div>
 {design_table("Beach")}
 <p class="note">Confirm bedrooms, layout and exact area against the selected villa's SPA and developer floor plan before making an offer. Developer reference: <a href="https://www.nakheel.com/en/media-centre/press-releases/news-detail/2025/05/06/on-palm-jebel-ali--the-beach-collection-is-set-to-take-luxury-coastal-living-to-new-heights" target="_blank" rel="noopener">Nakheel, Beach Collection, 6 May 2025</a>.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How to compare</span><h2>From design name to a sound decision.</h2></div>
 {steps([
   ("Start with the exact design and release", "A design name is not a complete specification. Identify the villa number and release, then match the floor plan, documented built-up area, plot area and façade.", ["Bedrooms, circulation and family space", "Pool, garden and shoreline relationship", "Documented area rather than rounded marketing figures"]),
   ("Compare two villas on the same framework", "Separate what is documented, what the seller reports and what still needs checking. A lower headline price is then assessed, not assumed to be better value.", ["Frond, orientation and position along the frond", "Plot relationship, outlook and neighbouring terraces", "Seller price, paid amount, outstanding balance and instalment dates"]),
   ("Example: same design, different position", "Two villas share a design, but one sits closer to the spine and the other closer to the tip. A buyer prioritising daily access may prefer the first; one seeking a particular outlook may investigate the second. Neither position establishes a premium without plot evidence and comparable pricing."),
   ("Example: price and cash timing are different questions", "Two seller prices look similar, yet the villas have different amounts paid and different next instalment dates. Compare the amount payable at transfer, outstanding developer obligations and transaction costs separately."),
   ("Turn the comparison into a current shortlist", "Share your budget, frond and orientation preferences, timing and payment-position preference. Mark returns up to three suitable options with the relevant details for each."),
 ])}
</div></section>
<!--FAQ-->
{continue_links([("/palm-jebel-ali-brochure-floor-plans", "Brochure, floor plans & payment plan"), ("/palm-jebel-ali-position-guide", "Compare frond and position"), ("/coral-collection-resale", "Explore Coral Villas"), ("/palm-jebel-ali-beach-vs-coral-resale-prices", "Beach vs Coral sold prices")])}
{cta_band("Compare the strongest Beach Villa opportunities.", "Share your budget, preferred position and timing. You receive a focused shortlist — not a generic property list.", "Hello Mark, please send me a private shortlist of Palm Jebel Ali Beach Collection resale villas with current pricing and payment positions.")}
'''
    return page("/beach-collection-resale", "Palm Jebel Ali Beach Villas Resale | Mark Darsy",
                "Palm Jebel Ali Beach Collection design library: 16 villa designs with built-up and floor-by-floor areas from Nakheel brochures, plus current resale listings by design.",
                "palm-jebel-ali-beach-villas.webp", body, faq=faqs()["beach"], crumb="Beach Collection")

# ---------------------------------------------------------------- CORAL
def coral():
    wide = ""
    for i, (slug, n, a, im) in enumerate([("coral-dune", "Coral Dune", "11,635.14", "coral-dune-floorplan-v2.jpg"),
                                           ("sunset-mirage", "Sunset Mirage", "11,701.12", "sunset-mirage-floorplan-v2.jpg")], 1):
        wide += f'''<article class="design wide reveal" id="{slug}"><div><span class="num">{i:02d}</span><h3>{n}</h3><span class="small">6 bedrooms · Coral Collection</span>{arch(n)}<div class="area">{a} sq ft</div><span class="small">Brochure built-up area · indicative developer plan</span><br><a class="btn btn-line" href="{wa(f"Hello Mark, please send me current {n} resale opportunities on Palm Jebel Ali with price and payment position.")}" target="_blank" rel="noopener">Ask Mark about {n}</a></div><figure>{img(im, f"{n} indicative developer floor plan showing floors and area schedule")}</figure></article>'''
    more = ""
    for j, n in enumerate(CORAL_MORE, 3):
        more += f'<article class="design reveal" id="{n.lower().replace(" ", "-")}"><span class="num">{j:02d}</span><h3>{n}</h3><span class="small">Coral Collection</span>{arch(n)}<div class="area tbc">Area to confirm</div><a class="btn btn-line" href="{wa(f"Hello Mark, please send me the {n} floor plan and any current resale opportunities.")}" target="_blank" rel="noopener">Ask Mark about {n}</a></article>'
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali · Coral Collection</span><h1>Grand-scale waterfront villas, evaluated individually.</h1>
  <p class="lead">Palm Jebel Ali's larger coastal residences. The right purchase depends on the exact design, documented area, frond position, outlook and payment structure.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, please send me the current Palm Jebel Ali Coral Collection resale opportunities and floor plans.")}" target="_blank" rel="noopener">Request current options</a><a class="btn btn-line" href="/dubai-property-atlas">See villa listings</a></div></div>
 <figure class="reveal">{img("pja-beach-villas-evening.webp", "Large Palm Jebel Ali waterfront villa at sunset", eager=True)}</figure>
</div></section>

<section class="sec-cream" id="designs"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Design library</span><h2>Every Coral design, side by side.</h2>
 <p class="lead">Eleven Coral designs from approx. 11,200 to 12,200 sq ft, with floor-by-floor areas from Nakheel's own brochures — the fastest way to verify the design behind a resale advert.</p></div>
 {design_table("Coral")}
 <div class="designs mt">{wide}</div>
 <p class="note">Plans are indicative; final dimensions, orientation, materials and specifications are governed by the individual SPA. Architects as named by Nakheel for the latest release. Developer reference: <a href="https://www.nakheel.com/en/media-centre/press-releases/news-detail/2026/08/20/four-studios--one-shoreline--inside-the-latest-release-from-palm-jebel-ali-s-beach---coral-collections" target="_blank" rel="noopener">Nakheel, Beach &amp; Coral release, 20 August 2026</a>.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How to compare</span><h2>At this scale, the plot matters as much as the house.</h2></div>
 {steps([
   ("Confirm the individual specification", "Coral design names describe a collection, not an interchangeable product. Identify the release and exact villa, then check bedrooms, built-up area, plot dimensions, façade and floor plan against the documents.", ["Official floor plan and villa reference", "Documented built-up and plot areas", "Layout and bedroom relationships"]),
   ("Look beyond total square footage", "Compare the width of the plot facing the shoreline, garden and pool arrangement, usable outdoor space and how principal rooms open towards the water."),
   ("Assess privacy and the view corridor", "Review side setbacks, adjacent villa layouts, facing windows and terraces. Study the outlook against the current masterplan and site evidence rather than assuming a render guarantees a view.", ["Separation from neighbouring villas", "Shoreline frontage and beach relationship", "Visible and planned elements within the outlook"]),
   ("Example: similar scale, different usability", "Two Coral villas have similar built-up areas but different plot proportions and neighbouring terraces. One may suit large-scale entertaining; the other may need a closer privacy review."),
   ("Price the complete acquisition commitment", "Review the agreed seller price, amount already paid, outstanding balance and dated instalment schedule together with transaction costs. Verify seller authority and transfer requirements before committing."),
   ("Source opportunities with a clear brief", "Availability is confirmed villa by villa, including opportunities shared privately with owner permission when available. An introduction to a collection is not a promise of current inventory."),
 ])}
</div></section>
<!--FAQ-->
{continue_links([("/palm-jebel-ali-brochure-floor-plans", "Brochure, floor plans & payment plan"), ("/palm-jebel-ali-position-guide", "Evaluate plot and position"), ("/beach-collection-resale", "Compare Beach Villas"), ("/palm-jebel-ali-beach-vs-coral-resale-prices", "Beach vs Coral sold prices")])}
{cta_band("Build a private Coral Villa comparison.", "A focused comparison of current opportunities based on position, documentation and payment obligations.", "Hello Mark, please send me the current Palm Jebel Ali Coral Collection resale opportunities and floor plans.")}
'''
    return page("/coral-collection-resale", "Palm Jebel Ali Coral Villas Resale | Mark Darsy",
                "Palm Jebel Ali Coral Collection design library: 11 villa designs including Redwood, Hibiscus and Cranberry Sky with brochure areas, plus current resale listings by design.",
                "pja-beach-villas-evening.webp", body, faq=faqs()["coral"], crumb="Coral Collection")

# ---------------------------------------------------------------- ATLAS
FRONDS_LISTED = sorted({l[1] for l in LISTINGS})
# Frond letters follow Nakheel's frond locator on palmjebelali.ae: A to H run up one side of the spine
# from the trunk, I to P down the other. Positions are % of pja-fronds-lettered-map.webp (1200x410).
FROND_XY = {"A": (86.7, 48.8), "B": (75.8, 39.0), "C": (85.0, 30.2), "D": (67.5, 24.6), "E": (73.3, 14.6), "F": (60.8, 12.0), "J": (13.0, 40.5), "K": (15.0, 52.0), "L": (19.2, 65.1), "M": (24.2, 71.2), "N": (33.3, 73.4), "O": (44.6, 72.4), "P": (53.1, 76.8)}

def frond_map(link=True, focus=None):
    pins = ""
    for f, (x, y) in FROND_XY.items():
        if f == "J":  # new release, own page, no resale listings yet
            pins += f'<a class="pin pin-new{" pin-focus" if focus == "J" else ""}" href="/palm-jebel-ali-fronds/frond-j" style="left:{x}%;top:{y}%" aria-label="Frond J: new Nakheel release" title="Frond J: new Nakheel release">J</a>'
            continue
        n = sum(1 for l in LISTINGS if l[1] == f)
        lab = f"Frond {f}: {n} listed villa{'s' if n != 1 else ''}" if link else f"Frond {f}"
        badge = f'<i aria-hidden="true">{n}</i>' if link and n else ""
        cls = "pin" + ("" if n or not link else " pin-empty")
        tag, href = ("a", f' href="/dubai-property-atlas?frond={f}#listings" data-f="{f}"') if link and n else (("a", f' href="/palm-jebel-ali-fronds#frond-{f.lower()}"') if not link else ("span", ""))
        pins += f'<{tag} class="{cls}"{href} style="left:{x}%;top:{y}%" aria-label="{lab}" title="{lab}">{f}{badge}</{tag}>'
    return f'<div class="mp-scroll"><div class="mp">{img("pja-fronds-lettered-map.webp", "Palm Jebel Ali villa fronds with frond letters marked")}{pins}</div></div><p class="mp-hint">Swipe the map to see every frond.</p>'


def atlas():
    cards = ""
    for lid, fr, beds, title, price, alab, area, plot, ori in LISTINGS:
        psf = round(price / area) if area else None
        area_txt = f"{area:,} sq ft" if area else "To confirm"
        dn, how = listing_design((lid, fr, beds, title, price, alab, area, plot, ori))
        design_line = (f'<p class="small" style="margin:-6px 0 14px">Area matches Nakheel\'s <a href="/{"beach" if dict((d[0], d[1]) for d in DESIGNS)[dn] == "Beach" else "coral"}-collection-resale#{slug(dn)}">{dn}</a> brochure</p>' if how == "match" else "")
        psf_txt = f"Asking price · approx. AED {psf:,} per sq ft" if psf else "Asking price · area to confirm"
        summary = f"Frond {fr} · {title} · {beds} bedrooms · AED {price:,}"
        cards += f'''<article class="lst" data-id="{lid}" data-frond="{fr}" data-beds="{beds}" data-price="{price}" data-summary="{esc(summary)}">
 <div class="lst-top"><span>Frond {fr}</span><span>{beds} bedrooms</span></div>
 <div class="lst-body"><span class="tag">Off-plan resale</span><h3>{esc(title)}</h3>
 <div class="price">AED {price:,}</div><div class="price-sub">{psf_txt}</div>
 {design_line}<div class="spec"><div><span>{alab}</span>{area_txt}</div><div><span>Plot</span>{plot}</div><div><span>Orientation</span>{ori}</div><div><span>Developer payments</span>Statement required</div></div>
 <a class="tel" href="tel:{TEL}">Mark Darsy · <b>{PHONE}</b></a>
 <div class="acts"><a class="btn ask" href="{WA}" target="_blank" rel="noopener">Ask Mark about this villa</a><button class="btn btn-line add" type="button" aria-pressed="false">Add to shortlist</button></div></div>
</article>'''
    chips = "".join(f'<li>Frond {f} · {sum(1 for l in LISTINGS if l[1]==f)} listed</li>' for f in FRONDS_LISTED)
    body = f'''
<section class="phero" style="padding-bottom:30px"><div class="wrap">
 <span class="eyebrow">Property Atlas · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali villa listings.</h1>
 <p class="lead">Filter by bedrooms and frond, sort by price and shortlist villas. Send your shortlist to Mark to confirm availability, plot and remaining developer payments.</p>
</div></section>

<section id="listings" style="padding-top:20px"><div class="wrap">
 <div class="filters">
  <div class="field"><label for="f-beds">Bedrooms</label><select id="f-beds"><option value="all">All</option><option value="5">5 bedrooms</option><option value="6">6 bedrooms</option><option value="7">7 bedrooms</option></select></div>
  <div class="field"><label for="f-frond">Frond</label><select id="f-frond"><option value="all">All</option>{"".join(f'<option value="{f}">Frond {f}</option>' for f in FRONDS_LISTED)}</select></div>
  <div class="field"><label for="f-sort">Price</label><select id="f-sort"><option value="asc">Lowest first</option><option value="desc">Highest first</option></select></div>
  <span class="count" id="f-count" aria-live="polite"></span>
 </div>
 <div class="listings" id="listings-grid">{cards}</div>
 <p class="note">Asking prices, areas and availability are subject to confirmation. Price per sq ft is the asking price divided by the stated area, not a valuation. Summary by bedrooms and frond: <a href="/palm-jebel-ali-villa-prices">Palm Jebel Ali villa prices</a>.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Where they sit</span><h2>Listed villas by frond.</h2></div>
 <ul class="names reveal" style="justify-content:center;margin-bottom:28px">{chips}</ul>
 <div class="reveal">{frond_map()}</div>
 <p class="note center">Tap a frond to see its villas. Each pin marks the frond, not the plot. Frond letters follow Nakheel's official frond locator, shown on the developer's conceptual masterplan; Mark confirms each villa's exact plot position, orientation and outlook from its plot plan.</p>
</div></section>

<section id="estimator"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Plan your commitment</span><h2>Purchase costs &amp; remaining payments.</h2>
 <p class="lead">Estimate the main costs on a quoted price. Off-plan assignments need a separate transaction breakdown from the developer statement.</p></div>
 <div class="calc" id="calc">
  <div class="form" style="align-content:start">
   {field('Agreed / quoted price (AED)', '<input id="c-price" inputmode="numeric" placeholder="e.g. 21,000,000">', True)}
   {field('DLD fee allocation', '<select id="c-dld"><option value="4">4% — buyer bears full fee</option><option value="2">2% — buyer share only</option></select>')}
   {field('Agreed brokerage (%)', '<input id="c-brk" inputmode="decimal" value="2">')}
   {field('Other quoted costs (AED)', '<input id="c-oth" inputmode="numeric" placeholder="NOC, legal, bank…">', True)}
   <p class="small full">DLD states 2% seller + 2% buyer; allocation depends on your agreement (<a href="https://dubailand.gov.ae/en/eservices/property-sale-registration/" target="_blank" rel="noopener">DLD source</a>). VAT estimated at 5% on brokerage. Includes an AED 520 title allowance. Mortgage, NOC and assignment-specific charges are excluded unless entered.</p>
  </div>
  <div class="calc-out">
   <dl><div><dt>Price</dt><dd id="o-price"></dd></div><div><dt>DLD transfer fee</dt><dd id="o-dld"></dd></div><div><dt>Brokerage</dt><dd id="o-brk"></dd></div><div><dt>VAT on brokerage</dt><dd id="o-vat"></dd></div><div><dt>Title allowance</dt><dd id="o-title"></dd></div><div><dt>Other costs</dt><dd id="o-oth"></dd></div><div class="tot"><dt>Estimated total</dt><dd id="o-tot"></dd></div></dl>
   <h3 style="margin-top:30px;font-size:24px">Developer balance illustration</h3>
   <div class="form">{field('Original contract price (AED)', '<input id="b-price" inputmode="numeric">')}{field('Percentage paid', '<select id="b-paid"><option>20</option><option selected>40</option><option>60</option><option>80</option><option>100</option></select>')}</div>
   <dl style="margin-top:12px"><div><dt>Paid to developer</dt><dd id="o-paid"></dd></div><div><dt>Remaining developer balance</dt><dd id="o-bal"></dd></div></dl>
   <p class="small" style="margin-top:12px">Illustration only — request the developer statement and dated payment schedule for the exact villa.</p>
  </div>
 </div>
</div></section>

<!--FAQ-->
<section class="sec-dark"><div class="wrap g2" style="align-items:center">
 <div class="reveal"><span class="eyebrow">Two villas in mind?</span><h2>Compare the positions side by side.</h2><p class="lead">Frond, orientation, position along the frond, outlook, neighbours and payment status — in one structured comparison.</p><div class="btns"><a class="btn btn-gold" href="/palm-jebel-ali-position-guide#compare-positions">Open the comparison tool</a></div></div>
 <div class="advisor reveal">{img("mark-darsy-authentic-advisor-v2.webp", "Mark Darsy, Palm Jebel Ali resale specialist")}<div><span class="eyebrow">Your advisor</span><h3>Mark Darsy</h3><p>Palm Jebel Ali resale specialist · AED 200M+ in Palm Jebel Ali sales.</p><p class="small">Regalia Tower, 1st Floor, Business Bay, Dubai · <a href="{MAPS}" target="_blank" rel="noopener" style="color:var(--gold-lt)">Directions</a></p><p><a href="tel:{TEL}" style="font:500 26px var(--serif);text-decoration:none;color:var(--on-dark)">{PHONE}</a></p><a class="link" href="{wa("Hello Mark, please advise on my Palm Jebel Ali villa shortlist and payment obligations.")}" target="_blank" rel="noopener">WhatsApp Mark</a></div></div>
</div></section>
'''
    bar = f'''<div class="shortbar" role="region" aria-label="Your shortlist"><div class="wrap"><div><b>Your shortlist</b><span id="bar-n">0 villas selected</span></div><button class="btn btn-gold" id="bar-send" type="button">Send to Mark</button></div></div>'''
    return page("/dubai-property-atlas", f"Palm Jebel Ali Villas for Sale: {len(LISTINGS)} Resale Villas from {m(PRICE_MIN)}",
                "Palm Jebel Ali villas for resale by frond, bedrooms and asking price. Shortlist villas, estimate purchase costs and confirm remaining developer payments with Mark Darsy.",
                "palm-jebel-ali-villa.webp", body, extra=bar, faq=faqs()["atlas"], ld=listing_ld("/dubai-property-atlas"), crumb="Villa listings")

# ---------------------------------------------------------------- POSITION GUIDE
def position():
    nv = "Not verified"
    def opt(o):
        return f'''<fieldset><legend>Option {o[-1]}</legend>
 {field("Villa reference (optional)", f'<input name="{o}-ref">')}
 {field("Frond", sel(f"{o}-frond", [nv] + FRONDS))}
 {field("Orientation", sel(f"{o}-ori", [nv, "Sunrise", "Sunset"]))}
 {field("Position along frond", sel(f"{o}-pos", [nv, "Closer to spine", "Mid-frond", "Closer to tip"]))}
 {field("Outlook", sel(f"{o}-out", [nv, "Open-water outlook", "Water towards neighbouring frond", "Other outlook"]))}
 {field("Neighbour relationship", sel(f"{o}-nb", [nv, "Separation reviewed", "Needs closer review"]))}
 {field("Developer amount paid", sel(f"{o}-paid", [nv, "40%", "60%", "80%", "Other — confirm documents"]))}
</fieldset>'''
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali buying intelligence</span><h1>The villa is only half the decision.</h1>
  <p class="lead">Two villas with the same design can offer different privacy, outlook, access and resale appeal. Compare the individual position — not an unsupported frond ranking.</p>
  <div class="btns"><a class="btn btn-gold" href="#compare-positions">Compare two positions</a></div></div>
 <figure class="reveal">{img("pja-fronds-masterplan-v2.webp", "Palm Jebel Ali conceptual masterplan showing villa fronds", eager=True, cls="natural")}</figure>
</div></section>

<section class="sec-cream" id="compare-positions"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Position comparison</span><h2>Put two opportunities side by side.</h2>
 <p class="lead">Enter what you know. Unverified details stay visible instead of becoming assumptions. This is a starting brief, not a valuation.</p></div>
 <div id="cmp">
  <div class="form" style="margin-bottom:20px;max-width:420px">{field("What matters most?", '<select id="cmp-pri"><option>Balanced comparison</option><option>Privacy</option><option>Outlook</option><option>Daily access</option><option>Cash and instalment timing</option></select>', True)}</div>
  <div class="cmp">{opt("o1")}{opt("o2")}</div>
  <div class="cmp-res"><div class="table-wrap"><table><thead><tr><th>Comparison</th><th>Option 1</th><th>Option 2</th></tr></thead><tbody id="cmp-body"></tbody></table></div>
   <p class="small" id="cmp-todo" style="margin-top:16px"></p>
   <button class="btn btn-gold" id="cmp-send" type="button">Discuss these positions with Mark</button></div>
 </div>
</div></section>

<section><div class="wrap">
 {steps([
   ("Why identical designs deserve different evaluations", "A floor plan explains the house. It does not explain the neighbour relationship, daily access, orientation or outlook of its plot. Start with your priorities, then assess the evidence for each villa rather than ranking an entire frond."),
   ("Four position variables to check", "Use the same questions for every option so comparisons stay consistent.", ["Frond and access: where the plot sits and how it connects to the spine", "Side and orientation: the actual compass orientation of main rooms, garden and pool", "Position along the frond: closer to the spine, mid-frond or closer to the tip", "Plot, neighbours and outlook: separation, shoreline relationship and view corridor"]),
   ("How the variables interact", "No single feature settles the choice. A position nearer the tip may mean a longer drive along the frond, while orientation changes how the garden and pool suit your routine. A promising outlook still needs a review of nearby plots."),
   ("Example: access versus outlook", "Option 1 is closer to the spine with a documented sunset orientation. Option 2 is closer to the tip, but its neighbouring terraces and exact outlook still need review. A daily-access priority favours investigating Option 1 first; an outlook priority calls for more evidence on Option 2 — it does not establish that Option 2 is worth more."),
   ("How this becomes your shortlist", "Budget, use, timing and non-negotiables come first. Suitable villas are then compared by unit identity, layout and plot information, and up to three options are presented with the differences that matter and the checks still outstanding.", ["Confirm the property reference and documents", "Compare position and usable layout together", "Record missing evidence and obtain clarification", "Review payment and transfer structure alongside the villa"]),
   ("Add the transaction overlay", "A favourable position still needs a clear acquisition structure: seller price, paid amount, outstanding developer balance, future instalments and transfer requirements."),
 ])}
</div></section>
<!--FAQ-->
{continue_links([("/beach-collection-resale", "Apply to Beach Villas"), ("/coral-collection-resale", "Apply to Coral Villas"), ("/dubai-property-atlas", "See current listings")])}
{cta_band("Request a plot-level evaluation.", "Share the villa or your shortlist. Mark compares position, orientation and payment information before you proceed.", "Hello Mark, I would like a Palm Jebel Ali frond and position evaluation for a villa I am considering.")}
'''
    return page("/palm-jebel-ali-position-guide", "Palm Jebel Ali Frond & Position Guide | Mark Darsy",
                "How frond, orientation, position along the frond, outlook, neighbouring plots and payment obligations affect a Palm Jebel Ali villa decision — with a two-villa comparison tool.",
                "pja-fronds-masterplan.webp", body, faq=faqs()["position"], crumb="Position Guide")

# ---------------------------------------------------------------- SELL
def sell():
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">For Palm Jebel Ali owners</span><h1>Give buyers a reason to choose your villa.</h1>
  <p class="lead">Similar listings make villas hard to tell apart. Clear documentation and property-specific positioning help qualified buyers understand your villa's value.</p>
  <div class="btns"><a class="btn btn-gold" href="#seller-enquiry">Request a resale review</a><a class="btn btn-line" href="tel:{TEL}">Call Mark</a></div></div>
 <figure class="reveal">{img("palm-jebel-ali-frond-villas.webp", "Palm Jebel Ali villas positioned along a waterfront frond", eager=True)}</figure>
</div></section>

<section class="sec-cream" id="seller-enquiry"><div class="wrap contact">
 <div class="reveal"><span class="eyebrow">Confidential seller enquiry</span><h2>Start with your villa's details.</h2>
  <p class="lead">Choose “Not sure” when a detail needs checking. Your details go to Mark privately, and WhatsApp opens with your brief so you can send it straight to him.</p>
  <div class="direct"><span class="small">Speak with Mark directly</span><a href="{wa("Hello Mark, I own a Palm Jebel Ali villa and would like a confidential resale review.")}" target="_blank" rel="noopener">{PHONE}</a></div></div>
 <form class="form reveal" data-wa="Hello Mark, I own a Palm Jebel Ali villa and would like a confidential resale review:">
  {field("Your name", '<input name="name" autocomplete="name" required>')}
  {field("Phone number", '<input name="phone" type="tel" autocomplete="tel" inputmode="tel" required><input name="_honey" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">')}
  {field("Villa collection", sel("coll", ["Not sure", "Beach Collection", "Coral Collection"]))}
  {field("Frond", sel("frond", ["Not sure"] + FRONDS))}
  {field("Orientation", sel("ori", ["Not sure", "Sunrise", "Sunset"]))}
  {field("Developer amount paid", sel("paid", ["Not sure", "40%", "60%", "80%", "Other — see details"]))}
  {field("Asking price band", sel("price", ["To discuss", "Below AED 20M", "AED 20M–25M", "AED 25M–30M", "AED 30M–40M", "AED 40M–50M", "AED 50M+"]))}
  {field("Preferred sale timing", sel("timing", ["Exploring options", "Within 1 month", "1–3 months", "3–6 months"]))}
  {field("Villa details", '<textarea name="notes" placeholder="Design, villa number if comfortable, anything buyers should know"></textarea>', True)}
  <div class="full"><button class="btn btn-gold" type="submit" style="width:100%">Prepare my seller enquiry</button><p class="small" style="margin-top:12px">This starts a private discussion. Marketing channels and any appointment are agreed separately.</p></div>
 </form>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How your sale is handled</span><h2>Positioned for serious buyers.</h2></div>
 {steps([
   ("Confidential resale review", "Review of the SPA, payment plan, unit details, plot relationship and the comparable evidence available — a practical positioning opinion, not an automated estimate."),
   ("Property-specific presentation", "The exact design, area, orientation, frond position, view relationship and payment status, with verified facts kept separate from developer renders."),
   ("Controlled buyer communication", "Presentation through agreed channels, answers to material buyer questions and clear feedback on genuine interest."),
   ("Negotiation and coordinated transfer", "Support through negotiation and the agreed transaction process, including documents, NOC steps and trustee-office arrangements."),
 ])}
</div></section>
<!--FAQ-->
{continue_links([("/palm-jebel-ali-position-guide", "Understand your villa's position"), ("/dubai-property-atlas", "See current asking prices")])}
'''
    return page("/sell-your-palm-jebel-ali-villa", "Sell Your Palm Jebel Ali Villa | Mark Darsy",
                "Confidential Palm Jebel Ali resale guidance for owners: document review, pricing context, property-specific positioning and coordinated transfer support.",
                "palm-jebel-ali-frond-villas.webp", body, faq=faqs()["sell"], crumb="Sell your villa")


# ---------------------------------------------------------------- CASH NEEDED CALCULATOR (Mark 10 Dec)
PLANS = {  # official Nakheel payment plans (DHRE broker toolkit PDFs)
    "launch2024": {"name": "Villa launch, Nov 2024 (handover Nov 2028)", "src": "Nakheel PJA price & payment plan (starting price AED 18.1M)",
                   "steps": [("On booking", None, 20), ("Apr 2025", "2025-04", 5), ("Aug 2025", "2025-08", 5), ("Dec 2025", "2025-12", 10), ("Apr 2026", "2026-04", 5), ("Aug 2026", "2026-08", 5), ("Dec 2026", "2026-12", 10), ("Apr 2027", "2027-04", 5), ("Aug 2027", "2027-08", 10), ("Nov 2027", "2027-11", 5), ("Nov 2028 (handover)", "2028-11", 20)]},
    "frondf2025": {"name": "Frond F Villa Collection, Oct 2025 (handover Jan 2030)", "src": "Nakheel Frond F price & payment plan",
                   "steps": [("Down payment", "2026-09", 20), ("Feb 2027", "2027-02", 5), ("Jun 2027", "2027-06", 5), ("Oct 2027", "2027-10", 10), ("Feb 2028", "2028-02", 5), ("Jun 2028", "2028-06", 5), ("Oct 2028", "2028-10", 5), ("Feb 2029", "2029-02", 5), ("Jun 2029", "2029-06", 5), ("Oct 2029", "2029-10", 5), ("Jan 2030 (completion)", "2030-01", 30)]},
}

def cash_needed():
    plans_js = json.dumps({k: {"name": v["name"], "steps": v["steps"]} for k, v in PLANS.items()})
    body = f'''
<section class="phero"><div class="wrap">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali resale</span><h1>How much cash do you need today?</h1>
  <p class="lead">On an off-plan resale you pay the seller what they have already paid Nakheel plus their premium, then take over the remaining instalments. Enter the villa's price and original price to see the cash needed at transfer and what is left to pay Nakheel, month by month.</p></div>
</div></section>

<section class="sec-cream" id="cash"><div class="wrap calc2">
 <form class="form reveal" id="cash-form" onsubmit="return false">
  {field("Resale price (AED)", '<input id="k-price" inputmode="numeric" placeholder="e.g. 23,000,000">')}
  {field("Original price paid to Nakheel (AED)", '<input id="k-op" inputmode="numeric" value="18,100,000">')}
  {field("Payment plan", '<select id="k-plan"><option value="launch2024">Villa launch, Nov 2024</option><option value="frondf2025">Frond F, Oct 2025</option><option value="custom">Other: I know the % paid</option></select>')}
  {field("Paid to Nakheel so far (%)", '<input id="k-paid" inputmode="decimal">')}
  {field("DLD fee you pay", '<select id="k-dld"><option value="4">4%, buyer pays all</option><option value="2">2%, buyer share only</option></select>')}
  {field("Brokerage (%)", '<input id="k-brk" inputmode="decimal" value="2">')}
  {field("Other costs, e.g. Nakheel transfer fee (AED)", '<input id="k-oth" inputmode="numeric" value="0">', True)}
  <p class="small full">The original price starts at Nakheel's published launch price, AED 18.1M. Replace it with the villa's own figure from Property Monitor or the seller's SPA. "Paid so far" follows Nakheel's published plan up to today. The seller's statement of account is the final word.</p>
 </form>
 <div class="reveal cash-out" aria-live="polite">
  <p class="eyebrow">Cash needed at transfer</p><p class="cash-big" id="r-total">Enter a resale price</p>
  <dl><div><dt>Seller has paid Nakheel</dt><dd id="r-paid"></dd></div><div><dt>Seller's premium (price minus original)</dt><dd id="r-prem"></dd></div><div><dt>DLD transfer fee</dt><dd id="r-dld"></dd></div><div><dt>Brokerage + 5% VAT</dt><dd id="r-brk"></dd></div><div><dt>Title allowance</dt><dd id="r-title"></dd></div><div><dt>Other costs</dt><dd id="r-oth"></dd></div></dl>
  <p class="eyebrow" style="margin-top:22px">Still to pay Nakheel</p><p class="cash-mid" id="r-left"></p>
  <ol class="cash-steps" id="r-steps"></ol>
  <a class="btn btn-gold" id="r-wa" href="{wa("Hello Mark, please send me the full cash-required sheet for a Palm Jebel Ali resale villa.")}" target="_blank" rel="noopener" style="width:100%;margin-top:18px">Send me this sheet on WhatsApp</a>
  <p class="small" style="margin-top:10px">Estimate only. DLD states the 4% transfer fee is split 2% seller and 2% buyer unless agreed otherwise. Mortgage, NOC and legal costs are excluded unless you enter them.</p>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Nakheel payment plans</span><h2>The two published villa plans.</h2></div>
 <div class="grid2 reveal">{"".join(f'<div><h3>{esc(v["name"])}</h3><div class="table-wrap"><table class="plan"><thead><tr><th>Instalment</th><th>Share</th></tr></thead><tbody>' + "".join(f"<tr><td>{esc(n)}</td><td>{pc}%</td></tr>" for n, _, pc in v["steps"]) + f'</tbody></table></div><p class="small">Source: {esc(v["src"])}, DHRE broker toolkit.</p></div>' for v in PLANS.values())}</div>
</div></section>
<!--FAQ-->
{continue_links([("/dubai-property-atlas", "See current resale villas"), ("/palm-jebel-ali-resale-guide", "Read the resale guide")])}
<script>
(function(){{var P={plans_js};var $=function(i){{return document.getElementById(i)}};
function n(id){{return parseFloat(($(id).value||'').replace(/[^0-9.]/g,''))||0}}
function aed(v){{return 'AED '+Math.round(v).toLocaleString('en-US')}}
function ym(d){{return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')}}
var today=ym(new Date()),userPaid=false;
function planPaid(k){{var p=P[k];if(!p)return null;var t=0;p.steps.forEach(function(s){{if(!s[1]||s[1]<=today)t+=s[2]}});return t}}
function run(){{var k=$('k-plan').value,pp=planPaid(k);if(pp!==null&&!userPaid)$('k-paid').value=pp;
 var price=n('k-price'),op=n('k-op'),paid=Math.min(n('k-paid'),100),dl=price*(+$('k-dld').value)/100,b=price*n('k-brk')/100,bv=b*1.05,oth=n('k-oth'),title=price?520:0;
 var paidAmt=op*paid/100,prem=price-op,toSeller=paidAmt+prem,tot=toSeller+dl+bv+title+oth,left=op-paidAmt;
 $('r-paid').textContent=op?aed(paidAmt)+' ('+paid+'%)':'';$('r-prem').textContent=price&&op?aed(prem):'';$('r-dld').textContent=price?aed(dl):'';$('r-brk').textContent=price?aed(bv):'';$('r-title').textContent=price?aed(title):'';$('r-oth').textContent=aed(oth);
 $('r-total').textContent=price&&op?aed(tot):'Enter a resale price';$('r-left').textContent=op?aed(left):'';
 var ol=$('r-steps');ol.innerHTML='';
 if(P[k]&&op){{P[k].steps.forEach(function(s){{if(s[1]&&s[1]>today){{var li=document.createElement('li');li.textContent=s[0]+': '+aed(op*s[2]/100)+' ('+s[2]+'%)';ol.appendChild(li)}}}})}}
 var msg='Hello Mark, please send me the full cash-required sheet for a Palm Jebel Ali resale: price '+(price?aed(price):'tbc')+', original price '+(op?aed(op):'tbc')+', paid '+paid+'%. My estimate: '+(price&&op?aed(tot):'tbc')+' at transfer.';
 $('r-wa').href='{WA}?text='+encodeURIComponent(msg);}}
$('k-paid').addEventListener('input',function(){{userPaid=true}});$('k-plan').addEventListener('change',function(){{userPaid=$('k-plan').value==='custom'}});
document.querySelectorAll('#cash-form input,#cash-form select').forEach(function(x){{x.addEventListener('input',run);x.addEventListener('change',run)}});run();}})();
</script>
'''
    faq = [
        ("How much cash do I need to buy a Palm Jebel Ali villa on resale?", "The seller's paid amount plus their premium, plus the DLD transfer fee, brokerage with VAT and small title costs. On a villa with an original price of AED 18.1M on the Nov 2024 plan, the plan has called 60% by December 2026, so the seller has paid about AED 10.86M before any premium."),
        ("What is the Palm Jebel Ali payment plan?", "Nakheel's Nov 2024 villa plan is 20% on booking, then 5–10% instalments to November 2027, and 20% on handover in November 2028. The Frond F plan (Oct 2025) is 20% down, instalments to October 2029 and 30% on completion in January 2030."),
        ("Do I take over the remaining instalments?", "Yes. After transfer, the remaining instalments to Nakheel are yours, on the same dates as the seller's plan. Ask for the seller's statement of account to confirm the exact figures."),
    ]
    return page("/palm-jebel-ali-resale-cash-calculator", "Palm Jebel Ali Resale: Cash Needed Calculator | Mark Darsy",
                "Work out the cash needed to buy a Palm Jebel Ali villa on resale: seller's paid amount, premium, 4% DLD, brokerage and the remaining Nakheel instalments by date.",
                "pja-beach-villas-evening.webp", body, faq=faq, crumb="Cash needed calculator")

# ---------------------------------------------------------------- BEACH VS CORAL (DLD resales via Property Monitor)
def beach_vs_coral():
    from statistics import median as _med
    import datetime
    R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "pja_resales_pm.json")))
    rows = R["rows"]
    yr = "2025-12-04"
    G = [("Beach", "Beach Collection"), ("Coral", "Coral Collection"), ("Frond", "Villas recorded by frond (A–F, K, L)")]
    def mm(v): return f"AED {v/1e6:.2f}M"
    def psf(r): return r["p"] / r["bua"]
    summ = ""
    for k, name in G:
        x = [r for r in rows if r["g"] == k]; l = [r for r in x if r["d"] >= yr]
        summ += (f'<tr><td><b>{name}</b></td><td>{len(x)}</td><td>{len(l)}</td><td>{mm(_med([r["p"] for r in x]))}</td>'
                 f'<td>{mm(min(r["p"] for r in x))}–{mm(max(r["p"] for r in x))}</td><td>AED {round(_med([psf(r) for r in x])):,}</td>'
                 f'<td>{"AED " + format(round(_med([psf(r) for r in l])), ",") if l else "–"}</td></tr>')
    beds = ""
    for k, name in G[:2]:
        for b in sorted({r["b"] for r in rows if r["g"] == k}):
            x = [r for r in rows if r["g"] == k and r["b"] == b]
            beds += (f'<tr><td><b>{name}, {b} bedrooms</b></td><td>{len(x)}</td><td>{round(_med([r["bua"] for r in x])):,} sq ft</td>'
                     f'<td>{mm(_med([r["p"] for r in x]))}</td><td>{mm(min(r["p"] for r in x))}–{mm(max(r["p"] for r in x))}</td><td>AED {round(_med([psf(r) for r in x])):,}</td></tr>')
    def recent(k, n=8):
        out = ""
        for r in [r for r in rows if r["g"] == k][:n]:
            dd = datetime.date.fromisoformat(r["d"]).strftime("%d %b %Y")
            out += f'<tr><td>Frond {r["f"]}, {r["b"]} bedrooms</td><td>{dd}</td><td>{r["bua"]:,}</td><td>{r["plot"]:,}</td><td>{mm(r["p"])}</td><td>AED {round(psf(r)):,}</td></tr>'
        return out
    th_recent = "<thead><tr><th>Villa</th><th>Registered</th><th>BUA sq ft</th><th>Plot sq ft</th><th>Sold price</th><th>AED / sq ft</th></tr></thead>"
    bx = [r for r in rows if r["g"] == "Beach"]; cx = [r for r in rows if r["g"] == "Coral"]
    b7 = [r for r in bx if r["b"] == 7]; c7 = [r for r in cx if r["b"] == 7]
    bpsf = round(_med([psf(r) for r in bx])); cpsf = round(_med([psf(r) for r in cx]))
    body = f'''
<section class="phero"><div class="wrap">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali · DLD resales</span><h1>Beach vs Coral: resale prices 2026.</h1>
  <p class="lead">What owners actually sold for, not what portals ask. Every figure below comes from {len(rows)} villa resales registered with the Dubai Land Department between 4 December 2024 and 3 December 2026, read from Property Monitor. Coral villas are larger, so they sell higher in total and per square foot.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, please send me the latest Palm Jebel Ali Beach and Coral resale prices and what is available now.")}" target="_blank" rel="noopener">Get this month's sales on WhatsApp</a><a class="btn btn-line" href="/palm-jebel-ali-resale-cash-calculator">Work out the cash needed</a></div></div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Two years of registered sales</span><h2>Beach and Coral side by side.</h2>
 <p class="lead">Median Beach Collection resale: {mm(_med([r["p"] for r in bx]))} (AED {bpsf:,} per sq ft of built-up area). Median Coral Collection resale: {mm(_med([r["p"] for r in cx]))} (AED {cpsf:,} per sq ft). Seven-bedroom villas: Beach median {mm(_med([r["p"] for r in b7]))} from {len(b7)} sales, Coral median {mm(_med([r["p"] for r in c7]))} from {len(c7)} sales.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Collection (as recorded)</th><th>Resales, 2 years</th><th>Last 12 months</th><th>Median sold</th><th>Lowest–highest</th><th>Median AED / sq ft</th><th>AED / sq ft, last 12 months</th></tr></thead><tbody>{summ}</tbody></table></div>
 <p class="note">Some transactions on the newer fronds are registered under the frond name rather than a collection, so they are shown as their own row instead of being guessed into Beach or Coral.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">By bedrooms</span><h2>Price by size within each collection.</h2></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Type</th><th>Resales</th><th>Median BUA</th><th>Median sold</th><th>Lowest–highest</th><th>Median AED / sq ft</th></tr></thead><tbody>{beds}</tbody></table></div>
 <p class="note">Where a row has one or two sales, treat it as a single data point, not a market price.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Latest registered resales</span><h2>Most recent Beach Collection sales.</h2></div>
 <div class="table-wrap reveal"><table>{th_recent}<tbody>{recent("Beach")}</tbody></table></div>
 <div class="sec-head reveal" style="margin-top:48px"><h2>Most recent Coral Collection sales.</h2></div>
 <div class="table-wrap reveal"><table>{th_recent}<tbody>{recent("Coral")}</tbody></table></div>
 <p class="note">Source: {esc(R["source"])}. Unit numbers are not shown. Prices are registered sale prices; a resale price on an off-plan villa includes what the seller had already paid the developer plus their premium.</p>
</div></section>
{continue_links([("/palm-jebel-ali-resale-cash-calculator", "Cash needed calculator"), ("/beach-collection-resale", "Explore Beach Villas"), ("/coral-collection-resale", "Explore Coral Villas"), ("/palm-jebel-ali-villa-prices", "Current asking prices")])}
'''
    faq = [
        ("Are Coral Collection villas more expensive than Beach Collection villas on Palm Jebel Ali?",
         f"Yes, in registered resales. Over the two years to 3 December 2026 the median Coral Collection resale was {mm(_med([r['p'] for r in cx]))} against {mm(_med([r['p'] for r in bx]))} for the Beach Collection, and Coral sold at a median AED {cpsf:,} per sq ft against AED {bpsf:,} for Beach. Coral villas are mostly seven-bedroom designs of about 11,500–12,000 sq ft."),
        ("How many Palm Jebel Ali villas have been resold?",
         f"{len(rows)} villa resales (owner to owner) were registered with the Dubai Land Department between 4 December 2024 and 3 December 2026, {len([r for r in rows if r['d'] >= yr])} of them in the last 12 months (Property Monitor)."),
        ("Are these asking prices or sold prices?",
         "Sold prices: each figure is a transaction registered with the Dubai Land Department, read from Property Monitor. Current asking prices are on the villa prices page and are usually higher."),
    ]
    return page("/palm-jebel-ali-beach-vs-coral-resale-prices", "Palm Jebel Ali Beach vs Coral Resale Prices 2026 (DLD sales) | Mark Darsy",
                f"Palm Jebel Ali Beach vs Coral Collection resale prices from {len(rows)} DLD-registered villa resales: median price, AED per sq ft, by bedrooms and latest sales.",
                "pja-beach-villas-evening.webp", body, faq=faq, crumb="Beach vs Coral resale prices")

# ---------------------------------------------------------------- GUIDE
def guide():
    psf_note = f"AED {PSF_MIN:,}–{PSF_MAX:,}"
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali resale guide</span><h1>Understand the property, payment and process.</h1>
  <p class="lead">A resale decision combines the villa itself with the seller's contract and payment position. These are the checks to complete before an offer.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, I would like you to review a Palm Jebel Ali resale opportunity and its payment position.")}" target="_blank" rel="noopener">Review an opportunity</a></div></div>
 <figure class="reveal">{img("pja-aerial-progress-overview-v2.webp", "Aerial project view of Palm Jebel Ali fronds", eager=True)}</figure>
</div></section>
<section style="padding-top:20px"><div class="wrap">
 {steps([
   ("Match the exact property", "Confirm the unit and plot identity, design, bedrooms, documented areas, frond position and supporting developer documents. Do not rely only on portal descriptions or generic floor plans."),
   ("Review the seller's position", "Understand how much has been paid, what remains outstanding, when future instalments fall due and whether current transfer conditions are satisfied."),
   ("Compare total acquisition commitments", "Review the asking price, seller premium, outstanding developer balance, registration and transfer costs together, so your immediate cash requirement and future obligations are clear before negotiation."),
   ("Verify authority and current requirements", "Check the seller's authority and supporting documents, then confirm current developer, NOC and Dubai Land Department requirements for the transaction."),
   ("Coordinate the transfer", "Once terms are agreed, the conveyance process coordinates documents, NOC requirements and the trustee-office transfer. Scope and sequence depend on the transaction and current official requirements."),
 ])}
 <div class="btns"><a class="btn btn-line" href="/dubai-property-atlas#estimator">Estimate purchase costs</a><a class="btn btn-line" href="/palm-jebel-ali-position-guide">Compare positions</a></div>
</div></section>
<section class="sec-dark" id="investors"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Investor snapshot</span><h2>What the current resale market is asking.</h2>
 <p class="lead">Figures below are calculated from the villas currently presented in the Property Atlas. They describe advertised asking prices, not valuations or achieved sales.</p></div>
 <div class="kpis reveal">
  <div><b>{psf_note}</b><span>Asking price per sq ft across current listings (advertised price ÷ advertised area)</span></div>
  <div><b>AED {PRICE_MIN/1e6:.0f}M–{PRICE_MAX/1e6:.0f}M</b><span>Asking price range · 5 to 7 bedrooms</span></div>
  <div><b>40–80%</b><span>Typical seller payment positions to compare — the remaining balance follows the developer schedule</span></div>
 </div>
 <div class="g2 reveal">
  <div><h3>How off-plan resale works</h3><p>On a resale of an under-construction villa, the seller has already paid part of the developer price. You pay the agreed seller price at transfer and take over the remaining instalments. Two villas with similar headline prices can require very different cash today — so the amount payable at transfer and the future developer obligations are compared separately.</p><a class="link" href="/palm-jebel-ali-resale-cash-calculator">Work out the cash needed today</a></div>
  <div><h3>Two waterfront markets</h3><div class="table-wrap"><table>
   <thead><tr><th>Compare</th><th>Palm Jumeirah</th><th>Palm Jebel Ali</th></tr></thead>
   <tbody>
    <tr><td>Market stage</td><td>Established, completed island</td><td>Under development</td></tr>
    <tr><td>Pricing evidence</td><td>Completed sales by villa, plot and condition</td><td>Exact design, frond and seller payment position</td></tr>
    <tr><td>Ownership costs</td><td>Condition, running costs, renovation</td><td>Instalments, outstanding balance, transfer costs</td></tr>
    <tr><td>Timing</td><td>Occupancy and agreed possession</td><td>The unit's contractual delivery schedule</td></tr>
   </tbody></table></div></div>
 </div>
<div class="card reveal mt"><span class="eyebrow">Residency</span><h3>Golden Visa eligibility.</h3><p>The UAE 10-year Golden Visa for property investors applies to property valued at AED 2 million or more, subject to approval by the relevant authorities — every villa on this site is above that threshold. Nakheel and Meraas sales centres now offer Golden Visa facilitation for new and existing customers. Off-plan and resale eligibility conditions are set by the authorities and should be confirmed for the specific villa.</p><span class="small">Source: <a href="https://www.nakheel.com/media-centre/press-release/news-detail/2026/06/29/meraas-and-nakheel-enhance-customer-experience-with-dedicated-golden-visa-facilitation" target="_blank" rel="noopener" style="color:var(--gold-lt)">Nakheel, 29 June 2026</a></span></div>
  <div class="card reveal mt" style="margin-bottom:0"><span class="eyebrow">Official verification</span><h3>Verify the project, then evaluate the opportunity.</h3><p>Dubai Land Department's Project Status Enquiry shows a project's completion percentage and details by land number, project number or name.</p>
  <div class="btns" style="margin-top:8px"><a class="btn btn-line" href="https://realestateims.dubailand.gov.ae/Reports/IPMR.aspx?ZFIGbn%2b90aXPn%2f9TDVXDB1I6ghBWCGCQqictduCJuqk%3d" target="_blank" rel="noopener">Open DLD project record</a><a class="btn btn-line" href="https://dubailand.gov.ae/en/eservices/real-estate-project-status-landing/" target="_blank" rel="noopener">DLD Project Status</a></div></div>
  <p class="note">No figure on this website is a forecast of returns or appreciation. Asking prices, areas and availability are subject to confirmation against the individual villa's documents.</p>
</div></section>
<!--FAQ-->
{cta_band("Review a Palm Jebel Ali opportunity privately.", "Send the villa details. Mark identifies the key property and payment questions before you commit.", "Hello Mark, I would like you to review a Palm Jebel Ali resale opportunity and its payment position.", dark=False)}
'''
    return page("/palm-jebel-ali-resale-guide", "Palm Jebel Ali Resale Buying Guide | Mark Darsy",
                "A practical guide to Palm Jebel Ali resale checks: seller documents, developer payments, total acquisition cost, NOC coordination and transfer.",
                "pja-aerial-progress-overview-v1.webp", body, faq=faqs()["guide"], crumb="Buyer guide", faq_cream=False)


# ---------------------------------------------------------------- MARKET FIGURES & FAQ (shared by pages, schema and llms.txt)
def m(v): return f"AED {v/1e6:.1f}M".replace(".0M", "M")

def stats():
    by_beds = {}
    for l in LISTINGS: by_beds.setdefault(l[2], []).append(l)
    psf = [round(l[4] / l[6]) for l in LISTINGS if l[6]]
    beach = [d[3] for d in DESIGNS if d[1] == "Beach" and d[3]]
    coral = [d[3] for d in DESIGNS if d[1] == "Coral" and d[3]]
    return {"n": len(LISTINGS), "fronds": FRONDS_LISTED, "pmin": PRICE_MIN, "pmax": PRICE_MAX, "pmed": median([l[4] for l in LISTINGS]),
            "psfmin": min(psf), "psfmax": max(psf), "psfmed": median(psf), "beds": dict(sorted(by_beds.items())),
            "beach": (min(beach), max(beach), sum(1 for d in DESIGNS if d[1] == "Beach")),
            "coral": (min(coral), max(coral), sum(1 for d in DESIGNS if d[1] == "Coral"))}

def faqs():
    S = stats()
    bed_txt = "; ".join(f"{b}-bedroom villas {m(min(x[4] for x in ls))}–{m(max(x[4] for x in ls))}" if len(ls) > 1 else f"{b}-bedroom villas {m(ls[0][4])}" for b, ls in S["beds"].items())
    fr = ", ".join(S["fronds"][:-1]) + " and " + S["fronds"][-1]
    price = (f"How much does a resale villa on Palm Jebel Ali cost?",
             f"As of {UPDATED_TXT}, the {S['n']} resale villas presented on this site are advertised from {m(S['pmin'])} to {m(S['pmax'])}, a median of {m(S['pmed'])}. By size: {bed_txt}. Advertised price per square foot ranges from about AED {S['psfmin']:,} to AED {S['psfmax']:,} (median AED {S['psfmed']:,}). These are asking prices, not valuations or achieved sales. See <a href=\"/palm-jebel-ali-villa-prices\">Palm Jebel Ali villa prices</a> for the full breakdown.")
    collections = ("What is the difference between Beach Collection and Coral Collection villas?",
             f"Beach Collection villas are five- and six-bedroom homes with Nakheel brochure built-up areas of about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft. Coral Collection villas are larger six- and seven-bedroom residences of about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft. Designs come from studios including SAOTA, NAGA Architects, LW Design Group and LOCI Architecture. Compare them in the <a href=\"/beach-collection-resale#designs\">Beach</a> and <a href=\"/coral-collection-resale#designs\">Coral</a> design libraries.")
    handover = ("When will Palm Jebel Ali villas be handed over?",
             "Nakheel states that a phased handover of the first villas is scheduled to begin in late 2026 and continue through 2027. In its August 2026 update, Nakheel reported 728 villas on Fronds K–P in internal and external finishing and 544 villas on Fronds A–F at various construction stages. The delivery date for a specific villa is set by its contract (SPA), so confirm it villa by villa.")
    how = ("How does buying a Palm Jebel Ali villa on resale work before handover?",
             "On an off-plan resale, the seller has already paid part of the developer price. You pay the agreed seller price at transfer and take over the remaining developer instalments. The seller's documents and payment statement are reviewed, the developer's NOC is obtained, and the transfer is completed at a Dubai Land Department trustee office. Two villas with similar headline prices can require very different cash today, so the amount payable at transfer and future developer obligations are compared separately.")
    mark = ("Who is Mark Darsy?",
             f"Mark Darsy is a Dubai-based property adviser who specialises in Palm Jebel Ali resale villas, working from Regalia Tower, Business Bay. He has advised on more than AED 200 million of Palm Jebel Ali transactions, has purchased directly from the developer Nakheel and has VIP access to selected developer stock. Buyers receive a shortlist of up to three villas compared on frond, orientation, plot, outlook and remaining developer payments. Contact: {PHONE} (WhatsApp) or {EMAIL}. <a href=\"/about-mark-darsy\">About Mark Darsy</a>.")
    visa = ("Does a Palm Jebel Ali villa qualify for the UAE Golden Visa?",
             "The UAE 10-year Golden Visa for property investors applies to property valued at AED 2 million or more, subject to approval by the relevant authorities. Every villa on this site is above that threshold. Nakheel sales centres offer Golden Visa facilitation, but off-plan and resale eligibility conditions are set by the authorities and should be confirmed for the specific villa.")
    sellq = ("Can I sell my Palm Jebel Ali villa before handover?",
             "Yes. Palm Jebel Ali villas are bought and sold as off-plan resales before handover, with the buyer taking over the remaining developer payments. The sale is subject to the developer's NOC and transfer conditions in force at the time, which should be confirmed for your contract. Mark Darsy offers owners a <a href=\"/sell-your-palm-jebel-ali-villa\">confidential resale review</a>.")
    count = ("How many Palm Jebel Ali villas are available for resale?",
             f"As of {UPDATED_TXT}, {S['n']} advertised resale villas on Fronds {fr} are presented in the <a href=\"/dubai-property-atlas\">Property Atlas</a>. Availability changes quickly; Mark Darsy confirms each villa's availability, plot and remaining developer payments before you rely on it, and can advise on off-market and upcoming options.")
    psfq = ("What is the price per square foot of Palm Jebel Ali villas?",
             f"Across the {S['n']} villas currently presented, the advertised asking price per square foot ranges from about AED {S['psfmin']:,} to AED {S['psfmax']:,}, with a median of AED {S['psfmed']:,} ({UPDATED_TXT}). It is calculated as the asking price divided by the advertised area, so it is a comparison aid, not a valuation.")
    costs = ("What costs apply when buying a Palm Jebel Ali villa on resale?",
             "Beyond the agreed price, budget for the Dubai Land Department transfer fee of 4% (DLD states 2% seller and 2% buyer; the split depends on your agreement), agreed brokerage plus 5% VAT, title deed fees, the developer NOC fee and any legal or bank costs. On an off-plan resale you also take over the outstanding developer balance. The <a href=\"/dubai-property-atlas#estimator\">cost estimator</a> gives a first estimate.")
    nfronds = ("How many villa fronds does Palm Jebel Ali have?",
             "This site covers twelve villa fronds on Palm Jebel Ali: Fronds A–F and Fronds K–P. Each frond has a sunrise side and a sunset side, with plots running from the spine towards the tip. See <a href=\"/palm-jebel-ali-fronds\">Palm Jebel Ali frond by frond</a>.")
    advanced = ("Which Palm Jebel Ali fronds are most advanced in construction?",
             "According to Nakheel's August 2026 update, the 728 villas on Fronds K–P are in internal and external finishing, while the 544 villas on Fronds A–F are at various construction stages. On a resale, the stage affects how many developer instalments remain before handover.")
    best = ("Which frond is best on Palm Jebel Ali?",
             "No frond is best for every buyer. Orientation belongs to the individual plot, not the frond letter, and plots closer to the spine favour daily access while plots towards the tip are quieter and more open but a longer drive. Compare the exact plot's orientation, outlook, neighbours and payment position, using the <a href=\"/palm-jebel-ali-position-guide\">Position Guide</a>.")
    sunrise = ("What does sunrise side or sunset side mean on Palm Jebel Ali?",
             "Every frond has two sides. A sunrise-side villa receives the morning sun on its waterfront aspect; a sunset-side villa catches the evening sun. The actual compass orientation of the main rooms, garden and pool should be checked on the individual plot plan.")
    sell_docs = ("What do I need to sell my Palm Jebel Ali villa?",
             "Start with the SPA, the developer payment plan and statement showing the amount paid and outstanding balance, the villa and plot details (design, area, frond, orientation) and the owner's identification. These allow a resale review and accurate presentation to buyers.")
    sell_val = ("What affects the resale price of a Palm Jebel Ali villa?",
             "The exact design and documented area, frond and side, position along the frond, plot size and outlook, neighbouring plots, construction stage, how much has been paid to the developer and the remaining instalment schedule. Current advertised prices are listed in the <a href=\"/palm-jebel-ali-villa-prices\">villa prices</a> study.")
    checks = ("What should I check before buying a Palm Jebel Ali resale villa?",
             "Match the exact unit and plot to developer documents; review how much the seller has paid, what remains and when instalments fall due; compare the total acquisition commitment including transfer costs; verify the seller's authority and current developer, NOC and DLD requirements; then coordinate the transfer at a trustee office.")
    noc = ("What is a NOC in a Palm Jebel Ali resale?",
             "A NOC (no objection certificate) is issued by the developer, Nakheel, confirming it has no objection to the transfer. It is normally required before the transfer is registered with the Dubai Land Department, and its conditions and fee depend on the developer's current policy.")
    vs = ("Is Palm Jebel Ali or Palm Jumeirah a better villa purchase?",
             "They are different markets. Palm Jumeirah is an established, completed island priced on completed sales, condition and running costs. Palm Jebel Ali is under development, so pricing depends on the exact design, frond and the seller's payment position, and costs are driven by instalments and the outstanding balance.")
    beach_sizes = ("How big are Palm Jebel Ali Beach Collection villas?",
             f"Nakheel brochures list Beach Collection designs at about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft of built-up area, with five or six bedrooms (some five-bedroom designs add a family room). Designs include Blue Horizon, Sapphire, Tropical Mist, Acquamarina, Indigo Ocean, Mediterranean, Provence, Azure Blue, Pacific Breeze, Cyan Sky, Bluejay and Ocean Whisper.")
    coral_sizes = ("How big are Palm Jebel Ali Coral Collection villas?",
             f"Nakheel brochures list Coral Collection designs at about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft of built-up area, mostly with seven bedrooms; Coral Dune and Sunset Mirage have six. Designs include Coral Living, Cranberry Sky, Porcelain Roses, Red Aurora, Coral Dune, Sunset Mirage, Hibiscus, Terracotta, Ruby Sunset and Redwood.")
    built = ("Is Palm Jebel Ali being built, and will it be finished?",
             "Yes. Nakheel relaunched Palm Jebel Ali and reports more than AED 13 billion in construction and infrastructure contracts awarded. In its August 2026 update, the 728 villas on Fronds K–P were in internal and external finishing and the 544 villas on Fronds A–F at various construction stages, with a phased handover of the first villas scheduled from late 2026 through 2027.")
    worth = ("Is it worth investing in a Palm Jebel Ali villa?",
             "It depends on the specific villa, the price and the seller's payment position rather than the island as a whole. Compare the exact frond, orientation, plot and outlook, how much cash is due at transfer and how much remains payable to the developer, and the contractual delivery date. This site does not forecast returns or appreciation; current advertised asking prices are shown on the <a href=\"/palm-jebel-ali-villa-prices\">villa prices</a> page.")
    owner = ("Who is the developer of Palm Jebel Ali?",
             "Palm Jebel Ali is developed by Nakheel, the Dubai developer behind Palm Jumeirah, which is part of Dubai Holding. Villa payments before handover are made to Nakheel under each villa's sale and purchase agreement, and a resale needs Nakheel's NOC before transfer.")
    location = ("Where is Palm Jebel Ali?",
             "Palm Jebel Ali is on Dubai's southwestern coast off Jebel Ali, between Jebel Ali Port and the Jebel Ali Marine Sanctuary, with access from Sheikh Zayed Road (E11). Its villas sit on the fronds, each with a sunrise side and a sunset side. See the <a href=\"/palm-jebel-ali-fronds\">frond-by-frond guide</a>.")
    soldout = ("Is Palm Jebel Ali sold out?",
             "Nakheel releases Palm Jebel Ali villas in phases, and developer stock is often limited or fully allocated between releases. When it is, the way to buy is a resale from an existing owner, taking over the remaining developer payments. Mark Darsy works on resales and also has VIP access to selected developer stock when new releases happen.")
    contact = ("How do I contact a Palm Jebel Ali resale specialist?",
             f"Mark Darsy can be reached on WhatsApp or phone at {PHONE}, by email at {EMAIL}, or at Regalia Tower, 1st Floor, Business Bay, Dubai. Share your budget, preferred collection and timing to receive a shortlist of up to three villas.")
    return {
        "home": [price, soldout, collections, built, handover, how, worth, owner, mark, visa, sellq],
        "atlas": [count, psfq, costs, how],
        "prices": [price, psfq, costs, collections],
        "fronds": [nfronds, location, advanced, best, sunrise, built],
        "position": [best, sunrise],
        "sell": [sellq, sell_docs, sell_val],
        "guide": [checks, how, costs, noc, worth, soldout, owner, location, visa, vs],
        "beach": [beach_sizes, collections],
        "coral": [coral_sizes, collections],
        "about": [mark, contact],
    }

def listing_ld(path):
    items = []
    for i, (lid, fr, beds, title, price, alab, area, plot, ori) in enumerate(sorted(LISTINGS, key=lambda l: l[4]), 1):
        res = {"@type": "SingleFamilyResidence", "name": f"Palm Jebel Ali Frond {fr} · {title}", "numberOfBedrooms": beds,
               "containedInPlace": {"@id": PJA_ID}}
        if area: res["floorSize"] = {"@type": "QuantitativeValue", "value": area, "unitCode": "FTK"}
        items.append({"@type": "ListItem", "position": i, "item": {"@type": "Offer", "name": f"Frond {fr} · {beds}-bedroom villa · {title}",
                      "price": price, "priceCurrency": "AED", "url": f"{SITE}/dubai-property-atlas#listings",
                      "offeredBy": {"@id": ORG_ID}, "itemOffered": res, "businessFunction": "http://purl.org/goodrelations/v1#Sell"}})
    return [{"@type": "ItemList", "@id": SITE + path + "#listings", "name": f"Palm Jebel Ali resale villas ({UPDATED_TXT})",
             "numberOfItems": len(items), "itemListOrder": "https://schema.org/ItemListOrderAscending", "itemListElement": items}]

# ---------------------------------------------------------------- PRICES
def prices():
    S = stats()
    brows = ""
    for b, ls in S["beds"].items():
        ps = [l[4] for l in ls]; psf = [round(l[4] / l[6]) for l in ls if l[6]]
        brows += f'<tr><td><b>{b} bedrooms</b></td><td>{len(ls)}</td><td>{m(min(ps))}–{m(max(ps))}</td><td>{m(median(ps))}</td><td>{f"AED {median(psf):,}" if psf else "–"}</td></tr>'
    frows = ""
    for f in S["fronds"]:
        ls, ps, mpsf = frond_stats(f)
        frows += f'<tr><td><a href="/palm-jebel-ali-fronds/frond-{f.lower()}"><b>Frond {f}</b></a></td><td>{len(ls)}</td><td>{m(min(ps))}{"–" + m(max(ps)) if len(ps) > 1 else ""}</td><td>{f"AED {mpsf:,}" if mpsf else "–"}</td></tr>'
    lrows = ""
    for lid, fr, beds, title, price, alab, area, plot, ori in sorted(LISTINGS, key=lambda l: l[4]):
        lrows += f'<tr><td>Frond {fr}</td><td>{esc(title)}</td><td>{beds}</td><td>{f"{area:,}" if area else "To confirm"}</td><td><b>AED {price:,}</b></td><td>{f"AED {round(price / area):,}" if area else "–"}</td></tr>'
    body = f'''
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Market study · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali villa prices.</h1>
 <p class="lead">Current resale asking prices for Palm Jebel Ali villas, by bedrooms, frond and price per square foot, calculated from the {S["n"]} villas presented in the Property Atlas.</p>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="kpis reveal light">
  <div><b>{m(S["pmin"])}–{m(S["pmax"])[4:]}</b><span>Asking price range across {S["n"]} resale villas</span></div>
  <div><b>{m(S["pmed"])}</b><span>Median asking price</span></div>
  <div><b>AED {S["psfmed"]:,}</b><span>Median asking price per sq ft (range AED {S["psfmin"]:,}–{S["psfmax"]:,})</span></div>
 </div>
 <div class="sec-head reveal mt"><span class="eyebrow">Summary</span><h2>In short.</h2>
 <p class="lead">As of {UPDATED_TXT}, Palm Jebel Ali resale villas are advertised from {m(S["pmin"])} for a five- or six-bedroom Beach Collection villa to {m(S["pmax"])} for a seven-bedroom beach mansion. The median for five- and six-bedroom villas is AED {median([round(l[4]/l[6]) for l in LISTINGS if l[6] and l[2] < 7]):,} per sq ft of advertised area; price differences come mainly from plot size, frond position, orientation and how much of the developer price the seller has already paid.</p></div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">By bedrooms</span><h2>Asking prices by villa size.</h2></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Bedrooms</th><th>Listings</th><th>Asking range</th><th>Median price</th><th>Median AED/sq ft</th></tr></thead><tbody>{brows}</tbody></table></div>
 <div class="sec-head reveal mt"><span class="eyebrow">By frond</span><h2>Asking prices by frond.</h2></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Frond</th><th>Listings</th><th>Asking range</th><th>Median AED/sq ft</th></tr></thead><tbody>{frows}</tbody></table></div>
 <p class="note">These are asking prices. For what villas actually sold for, see <a href="/palm-jebel-ali-beach-vs-coral-resale-prices">Beach vs Coral resale prices from DLD sales</a>. A frond median from a few listings is only indicative. Full frond profiles, construction stage and released designs: <a href="/palm-jebel-ali-fronds">Palm Jebel Ali frond by frond</a>. Every listed villa, grouped into mansions and beachfront villas: <a href="/palm-jebel-ali-beachfront-villas">beachfront villas and mansions for sale</a>.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Every villa</span><h2>All {S["n"]} asking prices.</h2></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Frond</th><th>Villa</th><th>Beds</th><th>Area (sq ft)</th><th>Asking price</th><th>AED/sq ft</th></tr></thead><tbody>{lrows}</tbody></table></div>
 <p class="note">Method: advertised asking prices and areas as presented in the Property Atlas on {UPDATED_TXT}; price per sq ft is the asking price divided by the advertised area. Asking prices are not valuations or achieved sales, and no figure here is a forecast. Availability, area, plot and remaining developer payments must be confirmed against the individual villa's documents.</p>
 <div class="btns"><a class="btn btn-gold" href="/dubai-property-atlas">Shortlist these villas</a><a class="btn btn-line" href="/dubai-property-atlas#estimator">Estimate purchase costs</a></div>
</div></section>
<!--FAQ-->
{cta_band("Know what the right villa should cost.", "Tell Mark the villa or brief. You receive current asking evidence, position and payment details for up to three options.", "Hello Mark, please send me current Palm Jebel Ali villa prices for my brief.")}
'''
    return page("/palm-jebel-ali-villa-prices", f"Palm Jebel Ali Villa Prices ({UPDATED_TXT.split(" ", 1)[1]}) | Resale Asking Prices",
                f"Palm Jebel Ali villa resale prices, updated {UPDATED_TXT}: {m(S['pmin'])}–{m(S['pmax'])} asking, median AED {S['psfmed']:,}/sq ft. Breakdown by bedrooms, frond and every listed villa.",
                "palm-jebel-ali-villa.webp", body, faq=faqs()["prices"], ld=listing_ld("/palm-jebel-ali-villa-prices"), crumb="Villa prices")

# ---------------------------------------------------------------- ABOUT
def about():
    body = f'''
<section class="phero"><div class="wrap intro">
 <figure class="portrait reveal">{img("mark-darsy-authentic-advisor-v2.webp", "Mark Darsy, Palm Jebel Ali resale specialist", eager=True)}<figcaption>Mark Darsy · Dubai</figcaption></figure>
 <div class="reveal">
  <span class="eyebrow">About</span>
  <h1>Mark Darsy.</h1>
  <p class="lead">Mark Darsy is a Dubai-based property adviser who works on one market: Palm Jebel Ali resale villas. Buyers receive a shortlist of up to three villas compared properly; owners receive a confidential resale review and property-specific presentation to serious buyers.</p>
  <div class="stats">
   <div><b>AED 200M+</b><span>Palm Jebel Ali sales advised on</span></div>
   <div><b>Direct</b><span>Acquisitions purchased directly from Nakheel</span></div>
   <div><b>VIP</b><span>Access to selected developer stock and releases</span></div>
  </div>
  <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, I would like to discuss Palm Jebel Ali resale villas.")}" target="_blank" rel="noopener">WhatsApp Mark</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div>
 </div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How Mark works</span><h2>Position and value, <em>not volume.</em></h2></div>
 <div class="g3">
  <div class="card reveal"><h3>One market</h3><p>Palm Jebel Ali only: Beach and Coral Collection villas across Fronds A–F and K–P, tracked frond by frond with Nakheel's own brochure areas and construction updates.</p></div>
  <div class="card reveal"><h3>The shortlist is the service</h3><p>Up to three villas that genuinely match the brief, each compared on frond, orientation, plot relationship, outlook and the seller's remaining developer payments.</p></div>
  <div class="card reveal"><h3>Verified before relied on</h3><p>Asking prices, areas and availability are kept separate from what is documented. Every option is checked against its SPA, plot plan and developer statement before an offer.</p></div>
 </div>
</div></section>

<section><div class="wrap g2" style="align-items:start">
 <div class="reveal"><span class="eyebrow">Office</span><h2>Regalia Tower, Business Bay.</h2><p class="lead">{ADDRESS}</p><p class="small">Dubai Land Department broker registration (BRN) {BRN}</p><a class="link" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></div>
 <div class="reveal"><span class="eyebrow">Contact</span><p style="font:500 26px/1.4 var(--serif);margin:0"><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
 <div class="btns"><a class="btn btn-line" href="/dubai-property-atlas">Browse villa listings</a><a class="btn btn-line" href="/sell-your-palm-jebel-ali-villa">Sell your villa</a></div></div>
</div></section>
'''
    return page("/about-mark-darsy", "Mark Darsy | Palm Jebel Ali Resale Specialist, Dubai",
                "Mark Darsy is a Dubai-based Palm Jebel Ali resale villa specialist: AED 200M+ in Palm Jebel Ali sales advised on, direct Nakheel acquisitions and VIP access to developer stock.",
                "mark-darsy-authentic-advisor-v2.webp", body, faq=faqs()["about"], crumb="About Mark Darsy", ptype="ProfilePage")

# ---------------------------------------------------------------- PRIVACY
def privacy():
    secs = [("Information you may provide", "Your name, telephone number, property interest, budget or asking price, timing and any property details you choose to share."),
            ("How it is used", "To respond to your enquiry, assess suitable property opportunities, discuss a potential sale and coordinate related professional support. Your information is not sold as a contact list."),
            ("WhatsApp and external services", "When you submit an enquiry form, your details are emailed to Mark through a form delivery service (FormSubmit) so your enquiry reaches him, and WhatsApp opens with a prepared message that is shared only if you press Send. External platforms process information under their own terms and privacy policies. This website itself does not store form entries."),
            ("Website analytics", "This website uses Google Analytics to count visits and enquiry clicks so the site can be improved. It records anonymous usage information such as pages viewed, device type and approximate location, and does not receive the content of your enquiry."),
            ("Accuracy and retention", "Property requirements and availability change. You may ask for your enquiry information to be corrected or deleted, subject to any legitimate transaction, compliance or record-keeping obligations."),
            ("Contact", f'For privacy questions, contact Mark Darsy on <a href="tel:{TEL}">{PHONE}</a>.')]
    s = "".join(f'<h2 style="font-size:30px;margin-top:40px">{h}</h2><p>{t}</p>' for h, t in secs)
    body = f'''<section class="phero"><div class="wrap narrow"><span class="eyebrow">Privacy</span><h1 style="font-size:clamp(40px,6vw,64px)">How your enquiry information is handled.</h1>
<p class="lead">When you contact Mark through this website or WhatsApp, the information you provide is used to respond to your property enquiry, prepare relevant options and coordinate requested real estate services.</p>{s}</div></section>'''
    return page("/privacy", "Privacy Notice | Palm Jebel Ali Resale",
                "How enquiry information shared with Mark Darsy through palmjebelali-resale.com and WhatsApp is used and handled.",
                "palm-jebel-ali-villa.webp", body, crumb="Privacy")

def notfound():
    body = f'''<section class="phero" style="min-height:70vh;display:flex;align-items:center"><div class="wrap narrow"><span class="eyebrow">Page not found</span><h1>This villa has moved on.</h1>
<p class="lead">The page you were looking for isn't here. Browse the current listings or ask Mark directly.</p>
<div class="btns"><a class="btn btn-gold" href="/dubai-property-atlas">Browse villa listings</a><a class="btn btn-line" href="/">Home</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">WhatsApp Mark</a></div></div></section>'''
    html_ = head("/404", "Page Not Found | Palm Jebel Ali Resale", "The requested page could not be found.", "palm-jebel-ali-villa.webp").replace('<link rel="canonical" href="https://palmjebelali-resale.com/404">', '<meta name="robots" content="noindex">')
    return html_ + "\n" + header("") + body + footer()

def redirect(to):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting…</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{to}"><meta http-equiv="refresh" content="0; url={to}"><script>location.replace("{to}")</script></head><body><a href="{to}">Continue</a></body></html>'''

# ---------------------------------------------------------------- FRONDS
FRONDS_ALL = list("ABCDEF") + list("KLMNOP")
FRONDS_NAV = list("ABCDEF") + ["J"] + list("KLMNOP")  # Frond J has its own release page (frond_j)
LATEST_BEACH = ["Cyan Sky", "Cobalt", "Baia Luna", "Wave Crest", "Ocean Whisper", "Bluejay", "Blue Horizon", "Indigo Ocean", "Pacific Breeze", "Crystal Springs"]
LAUNCH1_BEACH = ["Blue Horizon", "Provence", "Indigo Ocean", "Sapphire", "Acquamarina", "Tropical Mist", "Azure Blue", "Mediterranean"]

def median(xs):
    xs = sorted(xs); n = len(xs)
    return None if not n else (xs[n // 2] if n % 2 else round((xs[n // 2 - 1] + xs[n // 2]) / 2))

def frond_stats(f):
    ls = [l for l in LISTINGS if l[1] == f]
    prices = [l[4] for l in ls]
    psf = [round(l[4] / l[6]) for l in ls if l[6]]
    return ls, prices, median(psf)

def fronds():
    rows, secs = "", ""
    for f in FRONDS_ALL:
        ls, prices, mpsf = frond_stats(f)
        kp = f in "KLMNOP"
        stage = "Internal &amp; external finishing" if kp else "Under construction"
        rng = f"AED {min(prices)/1e6:.1f}M–{max(prices)/1e6:.1f}M" if len(prices) > 1 else (f"AED {prices[0]/1e6:.1f}M" if prices else "–")
        if f == "K":
            rows += (f'<tr><td data-v="J"><a href="{FJ_ROUTE}"><b>Frond J</b></a></td><td data-v="3">New release (expression of interest)</td>'
                     f'<td data-v="0">–</td><td data-v="{FJ_ADS[6][0]}">Launch adverts {m(FJ_ADS[6][0])}–{m(FJ_ADS[5][1])}</td><td data-v="0">–</td></tr>')
        rows += (f'<tr><td data-v="{f}"><a href="/palm-jebel-ali-fronds/frond-{f.lower()}"><b>Frond {f}</b></a></td><td data-v="{1 if kp else 2}">{stage}</td>'
                 f'<td data-v="{len(ls)}">{len(ls) or "–"}</td><td data-v="{min(prices) if prices else 0}">{rng}</td>'
                 f'<td data-v="{mpsf or 0}">{f"AED {mpsf:,}" if mpsf else "–"}</td></tr>')
        beach = LATEST_BEACH if kp else sorted(set(LAUNCH1_BEACH + LATEST_BEACH), key=lambda n: [d[0] for d in DESIGNS].index(n))
        chips = "".join(f'<li><a href="/beach-collection-resale#{slug(n)}" style="text-decoration:none">{n}</a></li>' for n in beach)
        lst = ""
        for l in sorted(ls, key=lambda x: x[4]):
            dn, _ = listing_design(l)
            lst += f'<li><b>AED {l[4]:,}</b> · {l[2]} bedrooms{f" · {l[6]:,} sq ft" if l[6] else ""}{f" · {dn}" if dn else ""}{f" · {l[8]}" if l[8] not in ("To confirm",) else ""}</li>'
        lst_html = (f'<ul class="flist">{lst}</ul><a class="link" href="/dubai-property-atlas?frond={f}#listings">Shortlist Frond {f} villas</a>'
                    if ls else '<p class="small">No current advertised resale villas on this frond in the Atlas. Ask Mark for off-market and upcoming options.</p>')
        extra = ""
        if f == "F":
            extra = '<p class="small"><b>Latest release:</b> Nakheel unveiled 44 beachfront villas on Frond F in 10 designs (20 August 2026), from four architecture studios.</p>'
        status = ("Nakheel reports the 728 villas on Fronds K–P in internal and external finishing (August 2026)." if kp
                  else "Nakheel reports the 544 villas on Fronds A–F at various construction stages (August 2026).")
        secs += f'''<article class="card reveal frond" id="frond-{f.lower()}">
 <div class="frond-head"><span class="frond-l">{f}</span><div><h3><a href="/palm-jebel-ali-fronds/frond-{f.lower()}" style="color:inherit;text-decoration:none">Frond {f}</a></h3><span class="small">{stage} · {len(ls)} advertised resale villa{"s" if len(ls) != 1 else ""}{f" · median asking AED {mpsf:,}/sq ft" if mpsf else ""}</span></div></div>
 <p>{status}</p>{extra}
 <h4>Current resale asking prices</h4>{lst_html}
 <h4>Beach designs shown by Nakheel for {"Fronds K–P" if kp else "this frond"}</h4><ul class="names">{chips}</ul>
 <p class="small">Coral Collection designs are also released on this frond — see the <a href="/coral-collection-resale#designs">Coral design library</a>.</p>
 <div class="btns"><a class="btn btn-line" href="{wa(f"Hello Mark, I am interested in Frond {f} at Palm Jebel Ali. Please send me current resale options with price, orientation and payment position.")}" target="_blank" rel="noopener">Ask Mark about Frond {f}</a><a class="link" href="/palm-jebel-ali-fronds/frond-{f.lower()}" style="align-self:center">Frond {f} guide</a></div>
</article>'''
    total = len(LISTINGS)
    body = f'''
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Frond by frond · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali, frond by frond.</h1>
 <p class="lead">Construction stage, current resale asking prices, price per square foot and the designs released on each villa frond — in one place, so you can compare fronds before comparing villas.</p>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Overview</span><h2>All twelve villa fronds.</h2>
 <p class="lead">Based on {total} currently advertised resale villas in the Property Atlas and Nakheel's August 2026 construction update.</p></div>
 <div class="reveal" style="margin-bottom:28px">{frond_map(link=False)}<p class="note center">Where each frond sits, lettered from Nakheel's official frond locator. The twelve villa fronds covered in this study are marked. Tap a letter for its profile.</p></div>
 <div class="table-wrap reveal"><table class="sortable">
  <thead><tr><th>Frond</th><th>Stage</th><th>Listings</th><th>Asking range</th><th>Median AED/sq ft</th></tr></thead>
  <tbody>{rows}</tbody></table></div>
 <p class="note">Asking prices are advertised figures, not valuations or achieved sales, and a frond median from a few listings is only indicative. Price per sq ft uses the advertised built-up area where stated. Nakheel states a phased handover of the first villas from late 2026 through 2027; confirm the delivery date in each villa's contract.</p>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="card reveal"><span class="eyebrow">New release</span><h3><a href="{FJ_ROUTE}" style="color:inherit">Frond J: 33 Beach Collection villas</a></h3>
 <p>Nakheel's Frond J release: five designs, five and six bedrooms, with floor plans, masterplan plot numbers and advertised launch prices.</p><a class="link" href="{FJ_ROUTE}">Frond J guide</a></div></div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How to read a frond</span><h2>The frond is the start, not the answer.</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>Two sides per frond</h3><p>Every frond has a sunrise side and a sunset side. Orientation belongs to the individual plot, never to the frond letter.</p></div>
  <div class="card reveal"><h3>Spine to tip</h3><p>Plots closer to the spine favour daily access; plots towards the tip trade a longer drive for a quieter, more open position.</p></div>
  <div class="card reveal"><h3>Stage and timing</h3><p>Fronds K–P are further along in construction. On a resale, timing changes how many developer instalments remain before handover.</p></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-position-guide#compare-positions">Compare two villa positions</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Frond profiles</span><h2>Inside each frond.</h2></div>
 <div class="frond-grid">{secs}</div>
 <p class="note">Design availability reflects the designs Nakheel shows for each frond group on its official Palm Jebel Ali website; release and plot allocation vary, so confirm the exact villa with its SPA and plot plan. Sources: Nakheel press releases of 20 August 2026 and palmjebelali.ae.</p>
</div></section>
<!--FAQ-->
{cta_band("Choose the frond, then the villa.", "Tell Mark your preferred fronds, side and budget. You receive up to three villas compared on position, design and payment structure.", "Hello Mark, please help me choose between Palm Jebel Ali fronds and shortlist resale villas.")}
'''
    return page("/palm-jebel-ali-fronds", "Palm Jebel Ali Fronds A–P: Resale Prices & Status | Mark Darsy",
                "Compare every Palm Jebel Ali villa frond: construction stage, current resale asking prices, median price per sq ft and released Beach and Coral designs.",
                "pja-aerial-progress-overview-v1.webp", body, faq=faqs()["fronds"], crumb="Fronds A–P")

def frond_page(f):
    S = stats()
    ls, prices, mpsf = frond_stats(f)
    kp = f in "KLMNOP"
    stage = "in internal and external finishing" if kp else "under construction"
    status = ("Nakheel reports the 728 villas on Fronds K–P in internal and external finishing (August 2026 update)." if kp
              else "Nakheel reports the 544 villas on Fronds A–F at various construction stages (August 2026 update).")
    if f == "F":
        status += " On 20 August 2026 Nakheel unveiled 44 beachfront villas on Frond F in 10 designs from four architecture studios."
    beach = LATEST_BEACH if kp else sorted(set(LAUNCH1_BEACH + LATEST_BEACH), key=lambda n: [d[0] for d in DESIGNS].index(n))
    chips = "".join(f'<li><a href="/beach-collection-resale#{slug(n)}" style="text-decoration:none">{n}</a></li>' for n in beach)
    i = FRONDS_ALL.index(f)
    near = [x for x in (FRONDS_ALL[i - 1] if i else None, FRONDS_ALL[i + 1] if i + 1 < len(FRONDS_ALL) else None) if x]
    near_links = " · ".join(f'<a href="/palm-jebel-ali-fronds/frond-{x.lower()}">Frond {x}</a>' for x in near)
    others = "".join(f'<a href="/palm-jebel-ali-fronds/frond-{x.lower()}"{" aria-current=page" if x == f else ""}>{x}</a>' for x in FRONDS_NAV)
    msg = f"Hello Mark, I am interested in a villa on Frond {f} at Palm Jebel Ali. Please send me current resale options with price, orientation and payment position."
    if ls:
        rng = m(min(prices)) + ("–" + m(max(prices)) if len(prices) > 1 else "")
        rows = ""
        for l in sorted(ls, key=lambda x: x[4]):
            dn, _ = listing_design(l)
            rows += (f'<tr><td><b>{esc(l[3])}</b>{f"<br><span class=small>{dn}</span>" if dn else ""}</td><td>{l[2]}</td><td>AED {l[4]:,}</td>'
                     f'<td>{f"{l[6]:,} sq ft" if l[6] else "–"}</td><td>{esc(l[7])}</td><td>{esc(l[8])}</td></tr>')
        listing_html = f'''<div class="table-wrap reveal"><table><thead><tr><th>Villa</th><th>Beds</th><th>Asking price</th><th>Area</th><th>Plot</th><th>Orientation</th></tr></thead><tbody>{rows}</tbody></table></div>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Ask Mark about Frond {f} villas</a><a class="btn btn-line" href="/dubai-property-atlas?frond={f}#listings">Shortlist in the Property Atlas</a></div>'''
        lead = f"{len(ls)} advertised resale villa{'s' if len(ls) != 1 else ''} on Frond {f}, asking {rng}{f', median AED {mpsf:,} per sq ft' if mpsf else ''}. Frond {f} is {stage}."
        price_a = (f"As of {UPDATED_TXT}, {len(ls)} resale villa{'s are' if len(ls) != 1 else ' is'} advertised on Frond {f} at {rng}"
                   + (f", a median of AED {mpsf:,} per sq ft where the built-up area is stated" if mpsf else "")
                   + ". These are asking prices, not valuations or achieved sales. The amount due at transfer depends on how much the seller has already paid Nakheel.")
    else:
        listing_html = f'''<div class="card reveal"><h3>No Frond {f} villas currently advertised</h3><p>None of the resale villas presented in the Property Atlas are on Frond {f} right now. Owners on Frond {f} do sell privately, and Mark Darsy can check off-market and upcoming Frond {f} options for you.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Find me a Frond {f} villa</a><a class="btn btn-line" href="/dubai-property-atlas#listings">See all current listings</a></div></div>'''
        lead = f"Frond {f} is {stage}. No resale villas on Frond {f} are advertised in the Property Atlas right now; Palm Jebel Ali villas overall are asking {m(S['pmin'])}–{m(S['pmax'])}."
        price_a = (f"No resale villas on Frond {f} are presented in the Property Atlas as of {UPDATED_TXT}. Across Palm Jebel Ali, advertised resale villas range from {m(S['pmin'])} to {m(S['pmax'])}. "
                   f"Mark Darsy can check off-market and upcoming Frond {f} villas and compare them with similar villas on other fronds.")
    fq = [
        (f"How much is a villa on Frond {f}, Palm Jebel Ali?", price_a),
        (f"What is the construction status of Frond {f}?",
         status + " Nakheel states a phased handover of the first villas from late 2026 through 2027; confirm the delivery date in each villa's contract."),
        (f"Which villa designs are on Frond {f}?",
         f"Nakheel shows these Beach Collection designs for {'Fronds K–P' if kp else 'Fronds A–F'}: {', '.join(beach)}. Coral Collection designs are also released on the fronds. Release and plot allocation vary, so confirm the exact design with the villa's SPA and plot plan."),
        (f"Is Frond {f} sunrise or sunset facing?",
         f"Both. Like every Palm Jebel Ali frond, Frond {f} has a sunrise side and a sunset side, and plots run from the spine towards the tip. The orientation belongs to the individual plot, so check the compass direction of the main rooms, garden and pool on the plot plan."),
        (f"How do I buy or sell a villa on Frond {f}?",
         f"Contact Mark Darsy on WhatsApp or phone at {PHONE}. Buyers receive up to three villas compared on position, design and the seller's payment position; Frond {f} owners receive a confidential resale review."),
    ]
    body = f'''
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow"><a href="/palm-jebel-ali-fronds" style="color:inherit">Fronds A–P</a> · Updated {UPDATED_TXT}</span>
 <h1>Frond {f}, Palm Jebel Ali.</h1>
 <p class="lead">{lead}</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp Mark about Frond {f}</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Current resale asking prices</span><h2>Frond {f} villas for sale.</h2></div>
 {listing_html}
 <p class="note">Asking prices are advertised figures, not valuations or achieved sales. Availability changes quickly; every villa is confirmed against its SPA, plot plan and developer statement before an offer.</p>
</div></section>

<section class="sec-cream"><div class="wrap g2" style="align-items:start">
 <div class="reveal"><span class="eyebrow">Construction</span><h2>Frond {f} status.</h2><p>{status}</p><p class="small">Nakheel states a phased handover of the first villas from late 2026 through 2027. See the <a href="/palm-jebel-ali-construction-update">construction update and completion date</a>.</p></div>
 <div class="reveal"><span class="eyebrow">Designs</span><h2>Beach designs for {"Fronds K–P" if kp else "Fronds A–F"}.</h2><ul class="names">{chips}</ul>
 <p class="small">Coral Collection designs are also released on the fronds; see the <a href="/coral-collection-resale#designs">Coral design library</a>.</p></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Choosing a villa on Frond {f}</span><h2>The plot matters more than the letter.</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>Sunrise or sunset side</h3><p>Frond {f} has both. Morning light suits some buyers, evening sun others; check the plot's real compass orientation.</p></div>
  <div class="card reveal"><h3>Spine to tip</h3><p>Plots nearer the spine favour daily access; plots towards the tip are quieter and more open but a longer drive.</p></div>
  <div class="card reveal"><h3>Payment position</h3><p>Two similar villas can need very different cash at transfer, depending on how much each seller has paid Nakheel.</p></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-position-guide">Read the Position Guide</a></div>
 <p class="note">Nearby: {near_links} · <a href="/palm-jebel-ali-fronds">All fronds compared</a></p>
 <nav class="names" aria-label="All fronds" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px">{others}</nav>
</div></section>
<!--FAQ-->
{cta_band(f"Looking at Frond {f}?", f"Tell Mark your budget, bedrooms and preferred side of Frond {f}. You receive up to three villas compared on position, design and payment structure.", msg)}
'''
    desc = (f"Frond {f} Palm Jebel Ali: " + (f"{len(ls)} resale villa{'s' if len(ls) != 1 else ''} asking {rng}" if ls else "resale villa search")
            + f", construction status, designs and sunrise/sunset plots. Updated {UPDATED_TXT}.")
    return page(f"/palm-jebel-ali-fronds/frond-{f.lower()}", f"Frond {f} Palm Jebel Ali: Villas, Resale Prices & Status | Mark Darsy",
                desc, "pja-aerial-progress-overview-v1.webp", body, faq=fq, crumb=f"Frond {f}",
                parent=("/palm-jebel-ali-fronds", "Fronds A–P"))

# ---- 3D map (viewer source: tools/map3d/, files served from site/map3d/) ----
MAP3D = "/palm-jebel-ali-3d-map"
# Villas per frond, bedrooms and built-up range: Property Monitor, read 4 Dec 2026 (Fronds G, H and J are not in that table)
FROND_SIZES = {
    "A": (104, "5 to 7", "7,308 to 12,010"), "B": (122, "5 to 7", "7,308 to 12,010"), "C": (144, "5 to 7", "7,308 to 12,010"),
    "D": (160, "5 to 7", "7,308 to 12,010"), "E": (150, "5 to 7", "7,308 to 12,430"), "F": (124, "5 to 7", "7,308 to 12,430"),
    "I": (20, "7", "11,222 to 12,165"), "K": (114, "5 to 7", "7,316 to 12,165"), "L": (140, "5 to 7", "7,316 to 12,165"),
    "M": (146, "5 to 7", "7,316 to 12,165"), "N": (130, "5 to 7", "7,316 to 12,165"), "O": (108, "5 to 7", "7,316 to 12,165"),
    "P": (90, "5 to 7", "7,316 to 12,165"),
}

def map3d_config():
    cards = {}
    for f in "ABCDEFGHIJKLMNOP":
        ask = {"t": "Ask on WhatsApp", "wa": 1, "href": wa(f"Hello Mark, I am looking at Frond {f} on your Palm Jebel Ali 3D map. Please send me the current resale options.")}
        if f == "J":
            cards[f] = {"sub": "New Nakheel release", "links": [{"t": "Frond J villas", "href": FJ_ROUTE + "/"}, ask]}
            continue
        if f not in FROND_SIZES:
            cards[f] = {"sub": "Ask Mark for the latest on this frond.", "links": [ask]}
            continue
        n, beds, bua = FROND_SIZES[f]
        ls, prices, _ = frond_stats(f) if f in FRONDS_ALL else ([], [], None)
        rows = [["Villas on this frond", n], ["Bedrooms", beds], ["Built-up area", bua + " sq ft"]]
        if ls:
            rows += [["Advertised resales", len(ls)], ["Asking", m(min(prices)) + (" to " + m(max(prices)).replace("AED ", "") if len(prices) > 1 else "")]]
        links = [{"t": f"Frond {f} villas", "href": f"/palm-jebel-ali-fronds/frond-{f.lower()}/"}] if f in FRONDS_ALL else []
        cards[f] = {"rows": rows, "links": links + [ask], "note": "Sizes: Property Monitor, 4 Dec 2026." + (f" Asking prices: adverts checked {UPDATED_TXT}." if ls else "")}
        if ls: cards[f]["tag"] = len(ls)
    return {"start": "pja", "fronds": cards, "t": {"fly": "Fly along the frond"}, "credits": {"pja": "Based on Nakheel's official aerial image. Villa shapes are simplified."}}

def map3d_box(tall=False):
    return (f'<div class="map3d-box{" tall" if tall else ""}" data-map3d="/map3d/config.json?v={VER}"><img src="/map3d/poster-pja.webp" width="1600" height="900" '
            f'alt="Palm Jebel Ali in 3D with every villa frond raised from Nakheel\'s aerial" loading="eager"></div>')

MAP3D_JS = f'<script type="module" src="/map3d/load.js?v={VER}"></script>'

def map3d_page():
    rows = ""
    for f, (n, beds, bua) in FROND_SIZES.items():
        name = f'<a href="/palm-jebel-ali-fronds/frond-{f.lower()}"><b>Frond {f}</b></a>' if f in FRONDS_ALL else f"<b>Frond {f}</b>"
        rows += f"<tr><td>{name}</td><td>{n}</td><td>{beds}</td><td>{bua} sq ft</td></tr>"
    faq = [
        ("How do I use the Palm Jebel Ali 3D map?", "Drag to turn the island through 360 degrees, pinch or use the plus and minus buttons to zoom, and tap a frond letter to fly in. Each frond opens a card with the number of villas, bedrooms, built-up range and any advertised resale villas."),
        ("Is the 3D map accurate?", "The layout is built from Nakheel's official aerial image of Palm Jebel Ali, so fronds, plots, roads and beaches sit where Nakheel shows them. Villa shapes are simplified and are not a drawing of a specific villa. Exact position, plot and orientation must be checked against the villa documents."),
        ("Which side of a frond gets sunrise or sunset?", "It depends on the frond and the row. Turn the map to see which way each row faces, use the sunset view, and ask Mark to confirm the orientation of a specific villa."),
    ]
    body = f'''
<section class="map3d-head"><div class="wrap">
 <span class="eyebrow">Palm Jebel Ali in 3D</span>
 <h1>See every frond <em>before you choose.</em></h1>
 <p class="lead">Turn the island through 360°, fly along a frond and see which villas face the open water. Tap a letter for villa numbers, sizes and advertised resale prices.</p>
</div></section>
<section class="map3d-sec">{map3d_box(tall=True)}</section>
<section><div class="wrap">
 <div class="sec-head"><span class="eyebrow">Frond by frond</span><h2>Villas and sizes on each frond.</h2></div>
 <div class="table-wrap"><table><thead><tr><th>Frond</th><th>Villas</th><th>Bedrooms</th><th>Built-up area</th></tr></thead><tbody>{rows}</tbody></table></div>
 <p class="small">Source: Property Monitor, read 4 December 2026. Fronds G, H and J are not in that table. <a href="{FJ_ROUTE}">Frond J</a> is a new Nakheel release with its own page.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, I was looking at your Palm Jebel Ali 3D map. Please help me choose a villa position.")}" target="_blank" rel="noopener">Ask Mark which position fits</a><a class="btn btn-line" href="/dubai-property-atlas">Browse villa listings</a></div>
</div></section>
'''
    return page(MAP3D, "Palm Jebel Ali 3D Map: See Every Villa Frond in 360°", "Interactive 3D map of Palm Jebel Ali. Turn the island 360°, fly along Fronds A to P and see villa numbers, sizes and advertised resale prices on each frond.",
                "pja-fronds-masterplan.webp", body, faq=faq, crumb="3D map", extra=MAP3D_JS)


def master_plan():
    S = stats(); F = faqs()
    cards = ""
    for f in FRONDS_ALL:
        ls, prices, mpsf = frond_stats(f)
        kp = f in "KLMNOP"
        info = (f"{len(ls)} advertised · from {m(min(prices))}" if ls else "Ask for off-market villas")
        if f == "K":
            cards += (f'<a class="card reveal" href="{FJ_ROUTE}" style="text-decoration:none;color:inherit">'
                      f'<span class="frond-l">J</span><h3>Frond J</h3><p class="small">New Nakheel release<br>33 Beach Collection villas</p></a>')
        cards += (f'<a class="card reveal" href="/palm-jebel-ali-fronds/frond-{f.lower()}" style="text-decoration:none;color:inherit">'
                  f'<span class="frond-l">{f}</span><h3>Frond {f}</h3><p class="small">{"Internal &amp; external finishing" if kp else "Under construction"}<br>{info}</p></a>')
    fq = [
        ("What is the Palm Jebel Ali master plan?",
         "Palm Jebel Ali is Nakheel's palm-shaped island off Jebel Ali on Dubai's southwestern coast. Its plan is a central spine with villa fronds on either side, enclosed by a crescent. This site covers the twelve villa fronds, A–F and K–P, where the Beach Collection and Coral Collection villas sit. Nakheel's published plan lists 7 islands, about 120 km of coastline and more than 90 km of beachfront."),
        ("How many villas are on Palm Jebel Ali?",
         "Nakheel's August 2026 construction update covers 1,272 villas on the villa fronds: 728 villas on Fronds K–P in internal and external finishing and 544 villas on Fronds A–F at various construction stages. New villas are released in phases, such as the 44 Frond F beachfront villas unveiled on 20 August 2026."),
        F["guide"][7] if F["guide"][7][0].startswith("Where") else ("Where is Palm Jebel Ali?", ""),
        ("Which Palm Jebel Ali fronds are most advanced?",
         "According to Nakheel's August 2026 update, Fronds K–P are furthest along, in internal and external finishing, while Fronds A–F are at various construction stages. Nakheel states a phased handover of the first villas from late 2026 through 2027; each villa's delivery date is set by its contract."),
        ("Does the master plan show which frond a villa is on?",
         "No. The developer's conceptual master plan does not mark the frond letters, and plot numbering is confirmed from each villa's individual plot plan. Mark Darsy confirms a villa's exact frond, side, position along the frond and outlook before you compare it."),
        ("Who developed Palm Jebel Ali?", F["guide"][6][1] if F["guide"][6][0].startswith("Who") else ""),
    ]
    fq = [x for x in fq if x[1]]
    msg = "Hello Mark, I am looking at the Palm Jebel Ali master plan. Please help me choose a frond and send current resale villas."
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Master plan · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali master plan.</h1>
 <p class="lead">How Palm Jebel Ali is laid out: the spine, the twelve villa fronds (A–F and K–P), where construction stands on each, and where resale villas are available today. {S["n"]} resale villas are currently advertised from {m(S["pmin"])} to {m(S["pmax"])}.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Ask Mark which frond fits</a><a class="btn btn-line" href="/dubai-property-atlas#listings">See resale villas</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <figure class="reveal">{img("pja-fronds-masterplan-v2.webp", "Palm Jebel Ali conceptual master plan showing the spine, villa fronds and crescent", eager=True, cls="natural")}</figure>
 <p class="note center">Developer's conceptual master plan. Frond letters are not marked on the plan; each villa's frond, side and position are confirmed from its individual plot plan.</p>
 <div class="facts-row reveal">
  <div><b>12</b><span>villa fronds, A–F and K–P</span></div>
  <div><b>1,272</b><span>villas in Nakheel's August 2026 update</span></div>
  <div><b>AED 13bn+</b><span>in construction and infrastructure contracts awarded</span></div>
 </div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Layout</span><h2>How the island is organised.</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>The spine</h3><p>The central trunk carries the road access from the mainland. Villas closer to the spine favour shorter daily drives.</p></div>
  <div class="card reveal"><h3>The fronds</h3><p>Villa fronds branch from the spine. Each has a sunrise side and a sunset side, with plots running from the spine towards the tip.</p></div>
  <div class="card reveal"><h3>Two construction groups</h3><p>Fronds K–P (728 villas) are in internal and external finishing; Fronds A–F (544 villas) are at various construction stages, per Nakheel's August 2026 update.</p></div>
 </div>
 <div class="facts-row reveal" style="margin-top:30px">
  <div><b>7</b><span>islands planned</span></div>
  <div><b>120 km</b><span>planned coastline</span></div>
  <div><b>90+ km</b><span>planned beachfront</span></div>
 </div>
 <p class="note">Planned figures as published by Nakheel, subject to change.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Frond by frond</span><h2>Choose a frond on the plan.</h2>
 <p class="lead">Each frond page shows its current resale asking prices, construction status and the designs released there.</p></div>
 <div class="g4">{cards}</div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-fronds">Compare all fronds</a><a class="btn btn-line" href="/palm-jebel-ali-position-guide">How to judge a villa position</a><a class="btn btn-line" href="/palm-jebel-ali-villa-prices">Villa prices</a></div>
</div></section>

<section class="sec-cream"><div class="wrap loc">
 <div class="reveal"><div class="ph map">{img("pja-connectivity-map-v2.webp", "Developer location map showing Palm Jebel Ali in relation to Dubai landmarks and airports")}</div></div>
 <div class="reveal"><span class="eyebrow">Location</span><h2>Off Jebel Ali, reached from Sheikh Zayed Road.</h2>
  <p>Palm Jebel Ali sits on Dubai's southwestern coast between Jebel Ali Port and the Jebel Ali Marine Sanctuary, with access from Sheikh Zayed Road (E11).</p>
  <div class="times"><div><span>Bluewaters Island</span><b>23 min</b></div><div><span>DWC Airport</span><b>25 min</b></div><div><span>Mall of the Emirates</span><b>27 min</b></div><div><span>Palm Jumeirah</span><b>28 min</b></div><div><span>Burj Al Arab</span><b>30 min</b></div><div><span>DXB Airport</span><b>40 min</b></div></div>
  <p class="small">Drive times as published by Nakheel.</p>
 </div>
</div></section>
<!--FAQ-->
{cta_band("Read the plan with someone who has bought on it.", "Mark Darsy has advised on more than AED 200M of Palm Jebel Ali transactions. Tell him your budget and preferred side, and receive up to three villas compared on frond, position and payment structure.", msg)}
"""
    return page("/palm-jebel-ali-master-plan", "Palm Jebel Ali Master Plan: Map of Fronds A–P, Villas & Progress",
                f"The Palm Jebel Ali master plan explained: the spine, twelve villa fronds (A–F, K–P), 1,272 villas, construction status and resale villas from {m(S['pmin'])}. Updated {UPDATED_TXT}.",
                "pja-fronds-masterplan.webp", body, faq=fq, crumb="Master plan")

def villa_rows(ls):
    out = ""
    for l in sorted(ls, key=lambda x: -x[4]):
        dn, _ = listing_design(l)
        out += (f'<tr><td><a href="/palm-jebel-ali-fronds/frond-{l[1].lower()}"><b>Frond {l[1]}</b></a></td><td><b>{esc(l[3])}</b>{f"<br><span class=small>{dn}</span>" if dn else ""}</td>'
                f'<td>{l[2]}</td><td>AED {l[4]:,}</td><td>{f"{l[6]:,} sq ft" if l[6] else "–"}</td><td>{esc(l[7])}</td></tr>')
    return ('<div class="table-wrap reveal"><table><thead><tr><th>Frond</th><th>Villa</th><th>Beds</th><th>Asking price</th><th>Area</th><th>Plot</th></tr></thead>'
            f'<tbody>{out}</tbody></table></div>')

def beachfront():
    S = stats(); F_VISA = next(x for x in faqs()['home'] if x[0].startswith('Does a Palm'))
    big = [l for l in LISTINGS if l[2] >= 7 or l[4] >= 30_000_000]
    rest = [l for l in LISTINGS if l not in big]
    msg = "Hello Mark, I am looking for a beachfront villa or mansion on Palm Jebel Ali. Please send me your current shortlist."
    fq = [
        ("Where can I buy a beachfront villa in Dubai?",
         f"Palm Jebel Ali is Dubai's newest beachfront villa address, with villas on twelve fronds built by Nakheel. As of {UPDATED_TXT}, {S['n']} resale villas are advertised there from {m(S['pmin'])} to {m(S['pmax'])}. Mark Darsy, a Palm Jebel Ali resale specialist, shortlists up to three villas for each buyer."),
        ("How much is a beachfront mansion on Palm Jebel Ali?",
         f"Seven-bedroom Coral Collection villas and beach mansions on Palm Jebel Ali are advertised from {m(min(l[4] for l in big))} to {m(max(l[4] for l in big))} as of {UPDATED_TXT}. Coral Collection designs measure about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft of built-up area in Nakheel's brochures. These are asking prices, not valuations or achieved sales."),
        ("What is the cheapest beachfront villa on Palm Jebel Ali?",
         f"The lowest advertised resale asking price on this site is {m(S['pmin'])}, for a five- or six-bedroom Beach Collection villa of about 7,300–7,900 sq ft. The cash needed at transfer also depends on how much the seller has already paid Nakheel."),
        ("Are Palm Jebel Ali villas luxury properties?",
         f"Yes. Every villa is a detached five- to seven-bedroom home on a frond, designed by studios including SAOTA, NAGA Architects, LW Design Group and LOCI Architecture, with built-up areas from about {S['beach'][0]:,.0f} to {S['coral'][1]:,.0f} sq ft in Nakheel's brochures."),
        F_VISA,
    ]
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Beachfront villas &amp; mansions · Updated {UPDATED_TXT}</span>
 <h1>Beachfront villas and mansions for sale in Dubai.</h1>
 <p class="lead">Palm Jebel Ali is Dubai's newest beachfront villa address. {S["n"]} resale villas are advertised today, from {m(S["pmin"])} for a five-bedroom beach villa to {m(S["pmax"])} for a seven-bedroom beach mansion, each compared by Mark Darsy on frond, orientation and the seller's payment position.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Get Mark's shortlist</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <figure class="reveal">{img("palm-jebel-ali-beach-villas.webp", "Developer imagery of Palm Jebel Ali beachfront villas on the shoreline", eager=True, cls="natural")}</figure>
 <div class="facts-row reveal">
  <div><b>{m(S["pmin"])}+</b><span>beachfront villas, five and six bedrooms</span></div>
  <div><b>{m(min(l[4] for l in big))}+</b><span>seven-bedroom mansions and Coral villas</span></div>
  <div><b>up to {S["coral"][1]:,.0f}</b><span>sq ft built-up (Nakheel brochures)</span></div>
 </div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Mansions</span><h2>Seven-bedroom mansions and Coral villas.</h2>
 <p class="lead">The largest homes on Palm Jebel Ali: Coral Collection residences and beach mansions, many on large plots.</p></div>
 {villa_rows(big)}
 <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, please send me your current Palm Jebel Ali mansion and Coral villa options.")}" target="_blank" rel="noopener">Ask about mansions</a><a class="btn btn-line" href="/coral-collection-resale">Coral Collection designs</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Beach villas</span><h2>Five- and six-bedroom beachfront villas.</h2></div>
 {villa_rows(rest)}
 <div class="btns"><a class="btn btn-line" href="/beach-collection-resale">Beach Collection designs</a><a class="btn btn-line" href="/dubai-property-atlas#listings">Compare in the Property Atlas</a><a class="btn btn-line" href="/palm-jebel-ali-villa-prices">Price analysis</a></div>
 <p class="note">Asking prices are advertised figures, not valuations or achieved sales. Every villa is confirmed against its SPA, plot plan and developer statement before an offer. Villa imagery is developer conceptual imagery.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Why buyers choose it</span><h2>A new island, built for villas.</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>Detached homes on the water</h3><p>Every home is a detached villa on a frond, with a sunrise or sunset side and plots running from the spine towards the tip.</p></div>
  <div class="card reveal"><h3>Architect-designed</h3><p>Designs from SAOTA, NAGA Architects, LW Design Group and LOCI Architecture, in Beach and Coral collections.</p></div>
  <div class="card reveal"><h3>Handover from late 2026</h3><p>Nakheel states a phased handover of the first villas from late 2026 through 2027. See the <a href="/palm-jebel-ali-master-plan">master plan</a>.</p></div>
 </div>
</div></section>
<!--FAQ-->
{cta_band("Find the right beachfront home.", "Mark Darsy has advised on more than AED 200M of Palm Jebel Ali transactions and has VIP access to selected Nakheel stock. Tell him your budget and bedrooms.", msg)}
"""
    return page("/palm-jebel-ali-beachfront-villas", f"Beachfront Villas for Sale in Dubai from {m(S['pmin'])} | Palm Jebel Ali",
                f"Luxury beachfront villas and mansions for sale on Palm Jebel Ali, Dubai: {S['n']} resale villas from {m(S['pmin'])} to {m(S['pmax'])}, five to seven bedrooms. Updated {UPDATED_TXT}.",
                "palm-jebel-ali-beach-villas.webp", body, faq=fq, crumb="Beachfront villas")

def vs_jumeirah():
    S = stats(); F_VS = next(x for x in faqs()['guide'] if x[0].startswith('Is Palm Jebel Ali or'))
    rows = [
        ("Developer", "Nakheel", "Nakheel"),
        ("Status", "Established and lived in, with homes completed and occupied", f"Under construction; Nakheel states a phased handover of the first villas from late 2026 through 2027"),
        ("What you buy on a resale", "A completed home, priced on recent sales, condition and running costs", "An off-plan villa: you take over the seller's contract and remaining payments to Nakheel"),
        ("Villa sizes", "Varies by community and age of the villa", f"Beach Collection about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft; Coral Collection about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft (Nakheel brochures)"),
        ("Current villa asking prices", "Ask Mark for a like-for-like comparison", f"{m(S['pmin'])}–{m(S['pmax'])} ({S['n']} resale villas, {UPDATED_TXT})"),
        ("Location", "Central Dubai coast, beside Dubai Marina and Al Sufouh", "Southwest coast off Jebel Ali, about 28 minutes' drive from Palm Jumeirah (Nakheel)"),
        ("Golden Visa", "Property of AED 2M or more can qualify, subject to approval", "Property of AED 2M or more can qualify, subject to approval"),
    ]
    trs = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    msg = "Hello Mark, I am comparing Palm Jumeirah and Palm Jebel Ali villas. Please advise and send me Palm Jebel Ali options."
    fq = [
        ("Is Palm Jebel Ali bigger than Palm Jumeirah?",
         "Yes. Palm Jebel Ali is the larger of Nakheel's two palm islands. Its villas sit on twelve fronds, A–F and K–P, and Nakheel's plan lists 7 islands, about 120 km of coastline and more than 90 km of beachfront."),
        ("Who developed Palm Jumeirah and Palm Jebel Ali?",
         "Both are Nakheel projects. Nakheel, part of Dubai Holding, built Palm Jumeirah and is now developing Palm Jebel Ali."),
        F_VS,
        ("Why buy Palm Jebel Ali instead of Palm Jumeirah?",
         f"Buyers choose Palm Jebel Ali for new, architect-designed detached villas of about {S['beach'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft, and for an off-plan payment structure where part of the price is paid to Nakheel over time. Buyers who want a completed home to move into now usually prefer Palm Jumeirah. The right choice depends on timing, budget and how you will use the home."),
        ("How far is Palm Jebel Ali from Palm Jumeirah?",
         "Nakheel lists the drive from Palm Jebel Ali to Palm Jumeirah at about 28 minutes, via Sheikh Zayed Road (E11)."),
    ]
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Comparison · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali vs Palm Jumeirah.</h1>
 <p class="lead">Both palms are by Nakheel, but buying a villa on each is a different decision. Palm Jumeirah is established and complete; Palm Jebel Ali offers new, larger villas bought as off-plan resales, with {S["n"]} currently advertised from {m(S["pmin"])}.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Ask Mark to compare</a><a class="btn btn-line" href="/palm-jebel-ali-beachfront-villas">See Palm Jebel Ali villas</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="table-wrap reveal"><table><thead><tr><th></th><th>Palm Jumeirah</th><th>Palm Jebel Ali</th></tr></thead><tbody>{trs}</tbody></table></div>
 <p class="note">Palm Jebel Ali figures from Nakheel brochures and its August 2026 update, and from advertised resale asking prices on this site. Golden Visa eligibility is decided by the UAE authorities for each property.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Which suits you</span><h2>Two different purchases.</h2></div>
 <div class="g2">
  <div class="card reveal"><h3>Palm Jumeirah suits you if</h3><ul><li>You want to move in or rent out now</li><li>You prefer pricing based on completed sales</li><li>You value an established neighbourhood</li></ul></div>
  <div class="card reveal"><h3>Palm Jebel Ali suits you if</h3><ul><li>You want a new, architect-designed villa</li><li>You prefer paying part of the price over time to Nakheel</li><li>You can wait for handover from late 2026 to 2027</li></ul></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-master-plan">Palm Jebel Ali master plan</a><a class="btn btn-line" href="/palm-jebel-ali-resale-guide">How an off-plan resale works</a></div>
</div></section>
<!--FAQ-->
{cta_band("Weighing the two palms?", "Tell Mark your budget, timing and how you will use the home. He will show you where Palm Jebel Ali fits, with up to three villas compared on position and payment structure.", msg)}
"""
    return page("/palm-jebel-ali-vs-palm-jumeirah", "Palm Jebel Ali vs Palm Jumeirah: Villa Prices, Sizes & Status Compared",
                f"Palm Jebel Ali vs Palm Jumeirah for villa buyers: status, villa sizes, prices from {m(S['pmin'])}, location and Golden Visa. Both by Nakheel. Updated {UPDATED_TXT}.",
                "pja-aerial-progress-overview-v1.webp", body, faq=fq, crumb="Palm Jebel Ali vs Palm Jumeirah")

def market_report():
    msg = "Hello Mark, I read your Q3 2026 prime villa market report. Please send me Palm Jebel Ali options that fit my budget."
    tiers = [
        ("Large-plot villas, Frond F", "6–7", "11,635–12,430", "AED 49.3M–53.5M", "4,232–4,381", "45–47%"),
        ("Frond F villas", "6", "7,723–8,320", "AED 30.5M–31.8M", "3,775–3,954", "50–52%"),
        ("Fronds D, E and M villas", "5–6", "7,308–8,369", "AED 18.7M–31.2M", "2,559–3,764", "53–68%"),
    ]
    trs = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td><td>{f}</td></tr>" for a, b, c, d, e, f in tiers)
    pj = [
        ("Average villa price", "AED 7,938 per sq ft", "+10.6%"),
        ("Villa resale transactions", "23", "−36.1%"),
        ("Villa resale value", "AED 1.275B", "−29.8%"),
        ("Gross rental yield", "3.62%", "—"),
        ("Average rent, 4-bedroom villa", "AED 1.17M a year", "−1.5%"),
        ("Average rent, 5-bedroom villa", "AED 2.29M a year", "+57.9%"),
        ("Average rent, 6-bedroom villa", "AED 3.15M a year", "+119.3%"),
    ]
    pjr = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in pj)
    mk = [
        ("Homes sold above US$10M, Q3 2026", "86 sales, US$1.57B", "Down 34% on Q3 2025"),
        ("Homes sold above US$10M, H1 2026", "296 sales, US$5.1B", "Value up 14% year on year"),
        ("Prime price index, 10 communities", "−5% quarter on quarter", "First quarterly dip since 2020"),
        ("Prime transaction volumes", "−29.4% year on year", "Buyers are more selective"),
        ("Mainstream prices", "Softer by 5–20%", "Depends on location"),
        ("2026 new supply pipeline", "160,000+ units", "Only 14% are villas"),
    ]
    mkr = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in mk)
    fq = [
        ("How much cheaper is Palm Jebel Ali than Palm Jumeirah per square foot?",
         "Villa sales registered on Palm Jebel Ali in October 2026 ranged from about AED 2,559 to AED 4,381 per sq ft. That is 45–68% below the Palm Jumeirah villa average of AED 7,938 per sq ft in Q3 2026."),
        ("Are Dubai prime property prices falling in 2026?",
         "Prices across Dubai's ten prime villa communities eased 5% between Q2 and Q3 2026, the first quarterly dip since 2020. Palm Jumeirah villa prices per sq ft were still 10.6% higher than a year earlier."),
        ("What rental yield do Palm Jumeirah villas make?",
         "Palm Jumeirah villas recorded a gross rental yield of about 3.62% in Q3 2026. Net yield is lower after service charges, fees and vacancy."),
        ("Can I rent out a Palm Jebel Ali villa now?",
         "Not yet. Palm Jebel Ali villas are still under construction, so there is no rental history. Buyers today purchase for capital value and future use, through an off-plan resale."),
    ]
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Market report · Q3 2026 · Updated 8 November 2026</span>
 <h1>Dubai prime villa market: Palm Jebel Ali vs Palm Jumeirah.</h1>
 <p class="lead">Palm Jebel Ali villas are selling at roughly half the price per square foot of Palm Jumeirah villas. This holds even as Dubai's prime market cools for the first time since 2020.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Discuss this report with Mark</a><a class="btn btn-line" href="/dubai-property-atlas">See available villas</a></div>
</div></section>

<section class="sec-dark"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">The three numbers</span><h2>The gap in one view.</h2></div>
 <div class="kpis reveal">
  <div><b>AED 7,938</b><span>Palm Jumeirah villas, average price per sq ft in Q3 2026, up 10.6% year on year</span></div>
  <div><b>AED 2,559–4,381</b><span>Palm Jebel Ali villas, price per sq ft on sales registered in October 2026</span></div>
  <div><b>−5%</b><span>Dubai prime price index, Q2 to Q3 2026: the first quarterly dip since 2020</span></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Dubai prime market</span><h2>Still deep at the top, but slowing.</h2>
 <p class="lead">Sales above US$10M remain strong in number, but volumes and prices have eased from the 2025 peak. Buyers now pay for value, not momentum.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Indicator</th><th>Figure</th><th>What it means</th></tr></thead><tbody>{mkr}</tbody></table></div>
 <p class="note">Palm Jebel Ali ranked third in Dubai for homes sold above US$10M in H1 2026, with 40 sales, before any villa was handed over.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Palm Jumeirah villas · Q3 2026</span><h2>Prices up, deals down.</h2>
 <p class="lead">Price per sq ft is still rising, but the number of villa resales fell by more than a third. At a 3.6% gross yield, Palm Jumeirah is a capital and lifestyle asset rather than a yield play.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Metric</th><th>Q3 2026</th><th>Change vs Q3 2025</th></tr></thead><tbody>{pjr}</tbody></table></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Palm Jebel Ali villas · October 2026</span><h2>Three clear price tiers.</h2>
 <p class="lead">In October 2026, 15 villa sales were registered on Palm Jebel Ali, totalling AED 592M. Even the top tier sits about 45% below the Palm Jumeirah villa average per sq ft.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Tier</th><th>Beds</th><th>Built-up area (sq ft)</th><th>Sale price</th><th>AED per sq ft</th><th>Below Palm Jumeirah</th></tr></thead><tbody>{trs}</tbody></table></div>
 <p class="note">Ranges show the lowest and highest registered sale in each tier during October 2026. Each villa's value depends on its frond, position, orientation and remaining payments.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">For investors</span><h2>The opportunity, and the risks.</h2></div>
 <div class="g2">
  <div class="card reveal"><h3>Why it works</h3><ul><li>New, larger beachfront villas at about half Palm Jumeirah's price per sq ft</li><li>Villas are only 14% of Dubai's 2026 supply pipeline</li><li>Palm Jumeirah villa stock is fixed; no new frond villas can be added</li><li>40 sales above US$10M in H1 2026, before handover</li></ul></div>
  <div class="card reveal"><h3>What to weigh</h3><ul><li>Prime prices eased 5% in Q3 2026, and sales above US$10M fell 34% year on year</li><li>No rental income until handover, so yield is not yet proven</li><li>Off-plan resales are less liquid than completed homes</li><li>Regional events can affect buyer sentiment</li></ul></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-vs-palm-jumeirah">Palm Jebel Ali vs Palm Jumeirah</a><a class="btn btn-line" href="/palm-jebel-ali-resale-guide">How an off-plan resale works</a><a class="btn btn-line" href="/palm-jebel-ali-villa-prices">Current asking prices</a></div>
</div></section>
<!--FAQ-->
{cta_band("Want the numbers for a specific villa?", "Tell Mark your budget and timing. He will compare up to three Palm Jebel Ali villas against these benchmarks, including the cash due at transfer and remaining payments.", msg)}
"""
    return page("/dubai-prime-villa-market-report", "Dubai Prime Villa Market Report Q3 2026: Palm Jebel Ali vs Palm Jumeirah | Mark Darsy",
                "Q3 2026 Dubai prime villa data: Palm Jumeirah villas at AED 7,938 per sq ft vs Palm Jebel Ali at AED 2,559–4,381. Prime prices, $10M+ sales, yields and risks.",
                "pja-beach-villas-evening.webp", body, faq=fq, crumb="Prime villa market report")

def nakheel_pja():
    S = stats(); F_OWNER = next(x for x in faqs()['guide'] if x[0].startswith('Who is the developer'))
    msg = "Hello Mark, I am interested in Nakheel's Palm Jebel Ali villas. Please advise on new releases and resale options."
    fq = [
        F_OWNER,
        ("Can I buy a Palm Jebel Ali villa directly from Nakheel?",
         "Nakheel sells Palm Jebel Ali villas in phased releases, and developer stock is often limited or fully allocated between releases. When it is, buyers purchase a resale from an existing owner. Mark Darsy has purchased directly from Nakheel and has VIP access to selected developer stock when releases happen, and also works on resales."),
        ("What did Nakheel release on Palm Jebel Ali most recently?",
         "On 20 August 2026 Nakheel unveiled 44 beachfront villas on Frond F in 10 designs from four architecture studios."),
        ("How far along is Nakheel's construction on Palm Jebel Ali?",
         "Nakheel reports more than AED 13 billion in construction and infrastructure contracts awarded. In its August 2026 update, the 728 villas on Fronds K–P were in internal and external finishing and the 544 villas on Fronds A–F at various construction stages, with a phased handover of the first villas from late 2026 through 2027."),
        ("Does a Palm Jebel Ali resale need Nakheel's approval?",
         "Yes. A resale before handover needs Nakheel's NOC under the transfer conditions in force at the time. The buyer takes over the remaining payments to Nakheel under the villa's sale and purchase agreement."),
    ]
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Developer · Updated {UPDATED_TXT}</span>
 <h1>Nakheel Palm Jebel Ali.</h1>
 <p class="lead">Palm Jebel Ali is developed by Nakheel, the developer behind Palm Jumeirah and part of Dubai Holding. Here is where Nakheel's villa programme stands, what it has released, and how to buy when developer stock is sold out.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Ask Mark about releases</a><a class="btn btn-line" href="/palm-jebel-ali-beachfront-villas">Villas for sale now</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="facts-row reveal">
  <div><b>AED 13bn+</b><span>in construction and infrastructure contracts awarded</span></div>
  <div><b>728</b><span>villas on Fronds K–P in internal and external finishing</span></div>
  <div><b>544</b><span>villas on Fronds A–F at various construction stages</span></div>
 </div>
 <p class="note">Nakheel, August 2026 update. Phased handover of the first villas from late 2026 through 2027.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Releases</span><h2>What Nakheel has launched.</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>Beach Collection</h3><p>Five- and six-bedroom villas of about {S["beach"][0]:,.0f}–{S["beach"][1]:,.0f} sq ft. <a href="/beach-collection-resale">See the designs</a>.</p></div>
  <div class="card reveal"><h3>Coral Collection</h3><p>Six- and seven-bedroom residences of about {S["coral"][0]:,.0f}–{S["coral"][1]:,.0f} sq ft. <a href="/coral-collection-resale">See the designs</a>.</p></div>
  <div class="card reveal"><h3>Frond F, August 2026</h3><p>44 beachfront villas in 10 designs from four architecture studios, unveiled on 20 August 2026. <a href="/palm-jebel-ali-fronds/frond-f">Frond F guide</a>.</p></div>
 </div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">How to buy</span><h2>From Nakheel, or as a resale.</h2></div>
 <div class="g2">
  <div class="card reveal"><h3>Direct from Nakheel</h3><p>Available only when Nakheel opens a release, and allocations go quickly. Mark Darsy has bought directly from Nakheel and has VIP access to selected developer stock.</p></div>
  <div class="card reveal"><h3>Resale from an owner</h3><p>Available any time. You take over the seller's contract and remaining Nakheel payments, subject to Nakheel's NOC. {S["n"]} resale villas are advertised now, from {m(S["pmin"])}.</p></div>
 </div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-resale-guide">Resale checks</a><a class="btn btn-line" href="/palm-jebel-ali-master-plan">Master plan</a><a class="btn btn-line" href="/palm-jebel-ali-vs-palm-jumeirah">Palm Jebel Ali vs Palm Jumeirah</a></div>
 <p class="note">Independent broker website; not affiliated with Nakheel. Nakheel and Palm Jebel Ali names remain their owners' property.</p>
</div></section>
<!--FAQ-->
{cta_band("Next release, or a resale today?", "Tell Mark your budget and preferred villa. He will tell you whether to wait for Nakheel's next release or buy a resale now.", msg)}
"""
    return page("/nakheel-palm-jebel-ali", "Nakheel Palm Jebel Ali: Villas, Releases & Resale | Mark Darsy",
                f"Nakheel's Palm Jebel Ali villas: construction status, Beach and Coral releases, the August 2026 Frond F launch, and how to buy direct or as a resale from {m(S['pmin'])}.",
                "pja-aerial-progress-overview-v1.webp", body, faq=fq, crumb="Nakheel Palm Jebel Ali")

def construction():
    S = stats()
    rows = ""
    for f in FRONDS_ALL:
        kp = f in "KLMNOP"
        ls, _, _ = frond_stats(f)
        rows += (f'<tr><td><a href="/palm-jebel-ali-fronds/frond-{f.lower()}"><b>Frond {f}</b></a></td>'
                 f'<td>{"Internal and external finishing" if kp else "At various construction stages"}</td>'
                 f'<td>{"Among the first villas due from late 2026" if kp else "Following the K–P group; confirm in the villa contract"}</td>'
                 f'<td>{len(ls) or "–"}</td></tr>')
    msg = "Hello Mark, please tell me the latest construction status and handover date for the Palm Jebel Ali villa I am interested in."
    fq = [
        ("When will Palm Jebel Ali be finished?",
         "Palm Jebel Ali has no single completion date. Nakheel states that a phased handover of the first villas is scheduled to begin in late 2026 and continue through 2027, starting with the more advanced fronds. Other parts of the island follow in later phases. The delivery date for a specific villa is the one in its sale and purchase agreement (SPA)."),
        ("Is Palm Jebel Ali finished?",
         f"Not yet, as of {UPDATED_TXT}. In Nakheel's August 2026 update, the 728 villas on Fronds K–P were in internal and external finishing and the 544 villas on Fronds A–F were at various construction stages. Nakheel reports more than AED 13 billion in construction and infrastructure contracts awarded."),
        ("When is the handover of Palm Jebel Ali villas?",
         "Nakheel states a phased handover of the first villas from late 2026 through 2027. Fronds K–P are furthest along. Always check the completion date in the villa's SPA, which can differ from general guidance, before you buy a resale."),
        ("Which fronds will be handed over first?",
         "Fronds K–P, where Nakheel reported 728 villas in internal and external finishing in August 2026. Fronds A–F, with 544 villas, were at various construction stages."),
        ("How does the construction stage affect a resale price?",
         "On an off-plan resale the buyer takes over the remaining payments to Nakheel. A villa closer to handover usually has fewer instalments left, so more of the price is paid at transfer. Mark Darsy compares villas on the cash due at transfer as well as the headline price."),
    ]
    body = f"""
<section class="phero" style="padding-bottom:30px"><div class="wrap narrow">
 <span class="eyebrow">Construction update · Updated {UPDATED_TXT}</span>
 <h1>Palm Jebel Ali completion date and construction update.</h1>
 <p class="lead">Palm Jebel Ali is not finished yet. Nakheel states a phased handover of the first villas from late 2026 through 2027. Fronds K–P are in internal and external finishing, and Fronds A–F are at various construction stages.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Ask Mark about a handover date</a><a class="btn btn-line" href="/palm-jebel-ali-beachfront-villas">Villas for sale now</a></div>
</div></section>

<section style="padding-top:10px"><div class="wrap">
 <div class="facts-row reveal">
  <div><b>Late 2026</b><span>first villa handovers begin, continuing through 2027</span></div>
  <div><b>728</b><span>villas on Fronds K–P in internal and external finishing</span></div>
  <div><b>544</b><span>villas on Fronds A–F at various construction stages</span></div>
 </div>
 <div class="aerials" style="margin-top:30px">
  <figure class="reveal"><div class="ph">{img("pja-aerial-progress-overview-v2.webp", "Aerial photograph of Palm Jebel Ali construction progress")}</div><figcaption><b>The complete palm</b><span class="small">Aerial photograph supplied by Mark Darsy.</span></figcaption></figure>
  <figure class="reveal"><div class="ph">{img("pja-aerial-progress-fronds-v2.webp", "Aerial photograph of villa rows under construction on Palm Jebel Ali fronds")}</div><figcaption><b>Villa rows on the fronds</b><span class="small">Aerial photograph supplied by Mark Darsy.</span></figcaption></figure>
 </div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Frond by frond</span><h2>Where each frond stands.</h2>
 <p class="lead">Stages from Nakheel's August 2026 update, with the number of resale villas currently advertised on each frond.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Frond</th><th>Stage (Nakheel, Aug 2026)</th><th>Handover guidance</th><th>Resale villas</th></tr></thead><tbody>{rows}</tbody></table></div>
 <p class="note">Nakheel publishes progress by frond group, not by individual frond. The completion date that binds you is the one in the villa's SPA; Mark checks it with the seller's developer statement before an offer.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Milestones</span><h2>What Nakheel has announced.</h2></div>
 {steps([
   ("Relaunch and contracts", "Nakheel relaunched Palm Jebel Ali and reports more than AED 13 billion in construction and infrastructure contracts awarded."),
   ("Beach and Coral releases", f"Villas were released in the Beach Collection (about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft) and the larger Coral Collection (about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft)."),
   ("August 2026 update", "728 villas on Fronds K–P in internal and external finishing; 544 villas on Fronds A–F at various construction stages. On 20 August 2026 Nakheel unveiled 44 beachfront villas on Frond F in 10 designs."),
   ("Handover", "A phased handover of the first villas is scheduled to begin in late 2026 and continue through 2027."),
 ], h="h3")}
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-master-plan">Master plan</a><a class="btn btn-line" href="/nakheel-palm-jebel-ali">Nakheel Palm Jebel Ali</a><a class="btn btn-line" href="/palm-jebel-ali-resale-guide">How a resale works</a></div>
 <p class="note">Source: Nakheel press releases, including 20 August 2026. Figures as published, subject to change.</p>
</div></section>
<!--FAQ-->
{cta_band("Buying before handover?", "Mark Darsy checks each villa's contracted completion date, the instalments left and the cash due at transfer, and compares up to three villas for you.", msg)}
"""
    return page("/palm-jebel-ali-construction-update", "When Will Palm Jebel Ali Be Finished? Completion Date & Construction Update",
                f"When will Palm Jebel Ali be finished? Phased villa handover from late 2026 through 2027; Fronds K–P in finishing, A–F under construction. Frond-by-frond status, updated {UPDATED_TXT}.",
                "pja-aerial-progress-overview-v1.webp", body, faq=fq, crumb="Construction update")

# ---------------------------------------------------------------- BROCHURE, FLOOR PLANS & PAYMENT PLAN (resale toolkit)
KIT = "/palm-jebel-ali-brochure-floor-plans"
def toolkit():
    S = stats()
    nb, nc = S["beach"][2], S["coral"][2]
    tiles = [
        ("Project brochure", "palm-jebel-ali-villa.webp", "Developer conceptual image of a Palm Jebel Ali villa",
         "The developer's overview of the island, both villa collections and the planned lifestyle. It sets the scene; it does not identify a villa, a plot or a seller.",
         "Hello Mark, please send me the current Palm Jebel Ali villa brochure.", "Send me the brochure", None),
        ("Beach Collection floor plans", "palm-jebel-ali-beach-villas.webp", "Developer conceptual image of a Palm Jebel Ali Beach Collection villa",
         f"{nb} Beach designs, about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft, with built-up and floor-by-floor areas taken from Nakheel's brochures.",
         "Hello Mark, please send me the Palm Jebel Ali Beach Collection floor plans.", "Send me Beach floor plans", ("/beach-collection-resale#designs", "Compare Beach designs")),
        ("Coral Collection floor plans", "coral-dune-floorplan-v2.jpg", "Indicative developer floor plan of the Coral Dune villa",
         f"{nc} Coral designs, about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft, the larger six- and seven-bedroom residences, with brochure areas by floor.",
         "Hello Mark, please send me the Palm Jebel Ali Coral Collection floor plans.", "Send me Coral floor plans", ("/coral-collection-resale#designs", "Compare Coral designs")),
        ("Master plan", "pja-fronds-masterplan-v2.webp", "Palm Jebel Ali conceptual master plan",
         "The spine, the twelve villa fronds and the crescent. The developer's plan does not letter the fronds, so each villa's frond and position are confirmed from its plot plan.",
         "Hello Mark, please send me the Palm Jebel Ali master plan and help me read it.", "Send me the master plan", ("/palm-jebel-ali-master-plan", "Read the master plan")),
        ("Gallery and film", "pja-beach-villas-evening.webp", "Developer conceptual image of Palm Jebel Ali waterfront villas at sunset",
         "Developer renders and the collection film. Useful for mood and architecture; current construction progress is a separate question.",
         "Hello Mark, please send me the Palm Jebel Ali gallery and collection video.", "Send me the gallery", ("/palm-jebel-ali-construction-update", "See construction progress")),
        ("Price and payment plan", "pja-aerial-progress-overview-v2.webp", "Aerial photograph of Palm Jebel Ali construction progress",
         "The developer's price list and payment plan apply to new sales. On a resale, what counts is the villa's own statement of account: paid to date, balance, and when each instalment falls due.",
         "Hello Mark, please explain how payments work on a Palm Jebel Ali resale villa and send me current options.", "Ask how resale payments work", ("/dubai-property-atlas#estimator", "Estimate purchase costs")),
    ]
    cards = ""
    for t, im, alt, txt, msg, btn, link in tiles:
        lk = f'<a class="link" href="{link[0]}">{link[1]}</a>' if link else ""
        cards += (f'<article class="card kit reveal"><div class="ph">{img(im, alt)}</div><h3>{t}</h3><p>{txt}</p>'
                  f'<div class="kit-act"><a class="btn btn-line" href="{wa(msg)}" target="_blank" rel="noopener">{btn}</a>{lk}</div></article>')
    rows = [
        ("Design and area", "Brochure floor plan and indicative built-up area", "The villa's SPA and its own floor plan, including the release it belongs to"),
        ("Location", "Conceptual master plan", "The plot plan: frond, sunrise or sunset side, position along the frond and neighbouring plots"),
        ("Price", "Launch price list", "The seller's asking price and how it compares with current listings for the same design and frond"),
        ("Payments", "Standard developer payment plan", "The statement of account: amount paid, outstanding balance and the date of each remaining instalment"),
        ("Transfer", "Not covered", "The developer's NOC conditions and the Dubai Land Department transfer requirements at the time of sale"),
        ("Images", "Conceptual renders", "Construction progress for that frond and, where possible, a site visit"),
    ]
    trs = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    idx = {}
    for d in DESIGNS: idx.setdefault(d[1], []).append(d[0])
    names = "".join(f'<p><b>{c} Collection.</b> ' + " · ".join(f'<a href="/{c.lower()}-collection-resale#{slug(n)}">{n}</a>' for n in ns) + "</p>" for c, ns in idx.items())
    ex = next(d for d in DESIGNS if d[0] == "Blue Horizon")
    fq = [
        ("Where can I get the Palm Jebel Ali brochure and floor plans?",
         f"Nakheel publishes a brochure, floor plans, a master plan, a gallery and a price and payment plan for the Beach and Coral Collections. Mark Darsy can send the current pack on WhatsApp ({PHONE}), and this site lists all {nb + nc} villa designs with their brochure areas on the <a href=\"/beach-collection-resale\">Beach Collection</a> and <a href=\"/coral-collection-resale\">Coral Collection</a> pages."),
        ("How many villa designs are there on Palm Jebel Ali?",
         f"This site tracks {nb} Beach Collection designs of about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft and {nc} Coral Collection designs of about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft, taken from Nakheel's brochures. New releases add designs, so a few areas are still marked as to be confirmed."),
        ("What is the payment plan on a Palm Jebel Ali resale villa?",
         "There is no single resale payment plan. The seller has already paid part of the developer price; you pay the agreed seller price at transfer and take over the remaining developer instalments on that villa's schedule. Ask for the villa's statement of account, which shows the amount paid, the balance and the date of each instalment. The <a href=\"/dubai-property-atlas#estimator\">purchase cost estimator</a> helps compare two villas."),
        ("Do brochure floor plans match the villa I am buying?",
         f"Treat them as indicative. Areas can change between releases: Blue Horizon is {ex[3]:,.2f} sq ft in its launch brochure and 7,307.73 sq ft in the latest release. The villa's SPA and its own floor plan and plot plan govern, so check them before an offer."),
        ("Are the brochure images of the actual villa?",
         "No. Brochure and gallery images are developer conceptual renders of the collections. They do not show a specific resale villa, its plot or its current construction stage."),
    ]
    msg = "Hello Mark, please send me the Palm Jebel Ali brochure, floor plans and payment information, and a shortlist of current resale villas."
    body = f"""
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Beach &amp; Coral Collection · Resale toolkit</span><h1>Palm Jebel Ali brochure, floor plans and payment plan.</h1>
  <p class="lead">Everything the developer publishes for the villa collections, in one place, with what each document tells a resale buyer and what it leaves out. Ask for any part of the pack on WhatsApp.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Request the full pack</a><a class="btn btn-line" href="/dubai-property-atlas#listings">See resale villas</a></div></div>
 <figure class="reveal">{img("palm-jebel-ali-frond-villas.webp", "Developer conceptual image of Palm Jebel Ali frond villas", eager=True)}</figure>
</div></section>

<section class="sec-cream" id="pack"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">The developer pack</span><h2>Six documents, read for resale.</h2>
 <p class="lead">Each one answers a different question. None of them, on its own, tells you whether a particular villa is good value.</p></div>
 <div class="g3">{cards}</div>
 <p class="note">Developer documents are the property of Nakheel and are shared for information. Images on this page are developer conceptual imagery, except the aerial photograph supplied by Mark Darsy.</p>
</div></section>

<section id="villa-documents"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Beyond the brochure</span><h2>The pack describes a collection. A resale is one villa.</h2>
 <p class="lead">Before an offer, each line of the marketing pack is replaced by the specific villa's own document.</p></div>
 <div class="table-wrap reveal"><table>
  <thead><tr><th>Question</th><th>The developer pack shows</th><th>For a resale villa, check</th></tr></thead>
  <tbody>{trs}</tbody></table></div>
 <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-resale-guide">Read the resale guide</a><a class="btn btn-line" href="/palm-jebel-ali-position-guide">Judge a villa's position</a></div>
</div></section>

<section class="sec-cream" id="design-index"><div class="wrap narrow">
 <div class="sec-head reveal"><span class="eyebrow">Design index</span><h2>Find a floor plan by design name.</h2>
 <p class="lead">Every design in the library, linked to its brochure areas and to any villa currently advertised with that design.</p></div>
 <div class="reveal">{names}</div>
</div></section>

<section id="owners"><div class="wrap narrow">
 <div class="card reveal"><span class="eyebrow">For owners</span><h3>Selling? Buyers will ask for the villa's own documents.</h3>
 <p>Serious buyers move faster when the SPA, the Oqood registration, the latest statement of account and the villa's floor plan and plot plan are ready. Mark reviews them with you in a confidential resale review before the villa is presented.</p>
 <a class="link" href="/sell-your-palm-jebel-ali-villa">Request a resale review</a></div>
</div></section>
<!--FAQ-->
{cta_band("Get the pack, then the shortlist.", "Ask for the brochure, floor plans or payment information. When you are ready, Mark returns up to three current villas compared on frond, position, plot and remaining payments.", msg)}
"""
    return page(KIT, "Palm Jebel Ali Brochure, Floor Plans & Payment Plan | Mark Darsy",
                f"Palm Jebel Ali brochure, Beach and Coral Collection floor plans ({nb + nc} designs), master plan, gallery and payment plan, explained for resale buyers. Request the pack on WhatsApp.",
                "palm-jebel-ali-frond-villas.webp", body, faq=fq, crumb="Brochure & floor plans")

PAGES = [  # route, name, summary (for llms.txt)
    ("/palm-jebel-ali-resale-cash-calculator", "Resale cash-needed calculator", "Cash needed at transfer for a Palm Jebel Ali off-plan resale villa (seller paid amount, premium, DLD, brokerage) and the remaining Nakheel instalments by date, from Nakheel's published payment plans."),
    ("/", "Home", "Palm Jebel Ali resale villas with Mark Darsy: the shortlist service, featured villas, collections, construction progress and contact."),
    ("/dubai-property-atlas", "Villa listings (Property Atlas)", "Every Palm Jebel Ali resale villa currently presented, with frond, bedrooms, asking price, area, plot, orientation and a purchase cost estimator."),
    ("/palm-jebel-ali-frond-e-beach-villa", "Featured listing: Frond E beach villa, AED 19,699,000", "Palm Jebel Ali Frond E Beach Collection villa (Crystal Springs, 5 bedrooms + family room, 8,465 sq ft BUA, 7,563 sq ft plot), off-plan resale with 45% paid on the Nakheel plan, asking AED 19,699,000, below the original Nakheel price. Contact Mark Darsy on WhatsApp +971 58 541 4999."),
    ("/palm-jebel-ali-beach-vs-coral-resale-prices", "Beach vs Coral resale prices", "Registered (DLD) Palm Jebel Ali villa resale prices, Beach vs Coral Collection: median price, AED per sq ft, by bedrooms and latest sales, from Property Monitor."),
    ("/palm-jebel-ali-villa-prices", "Villa prices", "Current Palm Jebel Ali resale asking prices by bedrooms, frond and price per square foot, with method notes."),
    ("/palm-jebel-ali-3d-map", "3D map", "Interactive 3D map of Palm Jebel Ali built from Nakheel's official aerial: turn 360 degrees, fly along Fronds A to P, villa numbers and built-up ranges per frond."),
    ("/palm-jebel-ali-fronds", "Fronds A–P", "Frond-by-frond study: construction stage, resale asking prices, median price per sq ft and released designs for the twelve villa fronds."),
    ("/palm-jebel-ali-master-plan", "Master plan", "The Palm Jebel Ali master plan explained: spine, twelve villa fronds, villa counts, construction status by frond group, location and drive times."),
    ("/palm-jebel-ali-beachfront-villas", "Beachfront villas & mansions", "Every advertised Palm Jebel Ali resale villa, split into seven-bedroom mansions and Coral villas and five- to six-bedroom beachfront villas, with prices and areas."),
    ("/palm-jebel-ali-vs-palm-jumeirah", "Palm Jebel Ali vs Palm Jumeirah", "Side-by-side comparison of the two Nakheel palms for villa buyers: status, what a resale means, villa sizes, prices, location and Golden Visa."),
    ("/dubai-prime-villa-market-report", "Prime villa market report (Q3 2026)", "Q3 2026 Dubai prime villa data: Palm Jumeirah villa price per sq ft, deals and yields vs registered Palm Jebel Ali villa sales, with market context and investor risks."),
    ("/nakheel-palm-jebel-ali", "Nakheel Palm Jebel Ali", "Nakheel as developer of Palm Jebel Ali: construction status, Beach and Coral releases, the August 2026 Frond F launch, and buying direct vs resale."),
    ("/palm-jebel-ali-construction-update", "Completion date & construction update", "When Palm Jebel Ali will be finished: Nakheel's phased handover guidance, construction stage by frond group, milestones and what it means for resale buyers."),
    ("/palm-jebel-ali-fronds/frond-j", "Frond J (new Nakheel release)", "Frond J Beach Collection release: 33 villas in five designs (Cyan Sky, Baia Luna, Wave Crest, Ocean Whisper, Bluejay), 5–6 bedrooms, 7,724–8,558 sq ft built-up, 7,372–7,682 sq ft plots, floor plans and masterplan plot numbers, advertised launch prices (AED 26.0M–26.8M, Dec 2026) and what Nakheel has not yet published (payment plan, handover)."),
    ("/palm-jebel-ali-fronds/frond-a", "Frond pages (A–F, K–P)", "One page per villa frond, e.g. /palm-jebel-ali-fronds/frond-a to /frond-p: current resale asking prices, construction status, designs and buying guidance for that frond."),
    ("/palm-jebel-ali-brochure-floor-plans", "Brochure, floor plans & payment plan", "The developer's brochure, Beach and Coral floor plans, master plan, gallery and payment plan, explained for resale buyers, with a design index and the villa documents to check."),
    ("/beach-collection-resale", "Beach Collection", "Beach Collection design library with Nakheel brochure built-up and floor-by-floor areas, architects and resale guidance."),
    ("/coral-collection-resale", "Coral Collection", "Coral Collection design library with Nakheel brochure areas, floor plans for Coral Dune and Sunset Mirage, and resale guidance."),
    ("/palm-jebel-ali-position-guide", "Position Guide", "How frond, orientation, position along the frond, outlook, neighbours and payments affect a villa decision; two-villa comparison tool."),
    ("/palm-jebel-ali-resale-guide", "Buyer guide", "Resale checks, how off-plan resale works, investor snapshot, Palm Jumeirah comparison, Golden Visa and DLD verification."),
    ("/sell-your-palm-jebel-ali-villa", "Sell your villa", "Confidential resale review and sale process for Palm Jebel Ali villa owners."),
    ("/about-mark-darsy", "About Mark Darsy", "Who Mark Darsy is, his Palm Jebel Ali track record, how he works and how to contact him."),
]

def llms(full=False):
    S = stats(); F = faqs()
    out = [f"# Palm Jebel Ali Resale · Mark Darsy", "",
           f"> palmjebelali-resale.com is Mark Darsy's independent advisory website for Palm Jebel Ali resale villas in Dubai (Nakheel's Beach and Coral Collections). "
           f"Villas are compared by frond, orientation, plot relationship, outlook and the seller's remaining developer payments; buyers receive a shortlist of up to three options. Last updated {UPDATED_TXT}.", "",
           "## Key facts", "",
           f"- Adviser: Mark Darsy, Palm Jebel Ali resale specialist, Regalia Tower, 1st Floor, Business Bay, Dubai, UAE.",
           f"- Contact: {PHONE} (phone and WhatsApp, {WA}); {EMAIL}; Instagram {INSTAGRAM}; YouTube {YOUTUBE}.",
           "- Track record: " + "; ".join(CREDS) + ".",
           f"- Current resale asking prices ({UPDATED_TXT}): {S['n']} villas from {m(S['pmin'])} to {m(S['pmax'])}, median {m(S['pmed'])}; about AED {S['psfmin']:,}–{S['psfmax']:,} per sq ft (median AED {S['psfmed']:,}). Asking prices, not valuations or achieved sales.",
           f"- Beach Collection: 5–6 bedrooms, about {S['beach'][0]:,.0f}–{S['beach'][1]:,.0f} sq ft (Nakheel brochures). Coral Collection: 6–7 bedrooms, about {S['coral'][0]:,.0f}–{S['coral'][1]:,.0f} sq ft.",
           "- Construction (Nakheel, August 2026): 728 villas on Fronds K–P in internal and external finishing; 544 villas on Fronds A–F at various construction stages; phased handover of the first villas from late 2026 through 2027.",
           "", "## Pages", ""]
    out += [f"- [{n}]({SITE}{r}): {d}" for r, n, d in PAGES]
    out += ["", "## Frequently asked questions", ""]
    seen = set()
    for k in ("home", "atlas", "prices", "fronds", "guide", "sell", "beach", "coral", "about"):
        for q, a in F[k]:
            if q in seen: continue
            seen.add(q)
            out += [f"### {q}", "", re.sub(r'<a href="([^"]+)">([^<]+)</a>', lambda mm: f"[{mm.group(2)}]({SITE + mm.group(1) if mm.group(1).startswith('/') else mm.group(1)})", a), ""] if full else [f"- {q}"]
    if full:
        out += ["## Current resale listings", "", "| Frond | Villa | Bedrooms | Area (sq ft) | Asking price (AED) | Plot | Orientation |", "|---|---|---|---|---|---|---|"]
        out += [f"| {l[1]} | {l[3]} | {l[2]} | {f'{l[6]:,}' if l[6] else 'To confirm'} | {l[4]:,} | {l[7]} | {l[8]} |" for l in sorted(LISTINGS, key=lambda l: l[4])]
        out += ["", "Asking prices, areas and availability are subject to confirmation against the individual villa's documents."]
    else:
        out += ["", "## Optional", "", f"- [Full text with answers and listings]({SITE}/llms-full.txt)"]
    out += ["", "Independent broker marketing. Palm Jebel Ali and Nakheel names and project imagery remain their owners' property.", ""]
    return "\n".join(out)

# ---------------------------------------------------------------- FROND E LISTING (ad landing page)
FE_PRICE = 19_699_000
FE_PERMIT = ""  # Trakheesi permit number; QR image shown until the number is confirmed
def frond_e():
    msg = "Hello Mark, I saw the Palm Jebel Ali Frond E beach villa (5 bedrooms + family room, AED 19,699,000). Please send the floor plan, payment schedule and next steps."
    gal = [("pja-frond-e-crystal-springs-living", "Living room opening to the pool, with the sea beyond"),
           ("pja-frond-e-crystal-springs-exterior", "Street elevation, G+2 with two covered parking spaces"),
           ("pja-frond-e-crystal-springs-lounge", "Second living area with full-height glazing"),
           ("pja-frond-e-crystal-springs-entrance", "Entrance hall and sculpted staircase"),
           ("pja-frond-e-crystal-springs-bedroom", "Bedroom with a view to the water"),
           ("pja-frond-e-crystal-springs-bathroom", "Principal bathroom"),
           ("pja-frond-e-crystal-springs-family-room", "Family room")]
    g = "".join(f'<figure class="reveal"><div class="ph">{img(n + ".webp", "Developer CGI: " + c)}</div><figcaption><b>{esc(c)}</b><span class="small">Developer CGI for illustration</span></figcaption></figure>' for n, c in gal)
    rows = [("Ground floor", "2,488.94"), ("First floor", "2,541.36"), ("First floor terraces", "499.34"), ("Second floor", "1,380.36"),
            ("Second floor terrace", "1,069.29"), ("Covered garage", "485.78"), ("Total built-up area", "8,465.06")]
    tbl = "".join(f'<tr{" style=font-weight:600" if i == len(rows)-1 else ""}><td>{a}</td><td style="text-align:right;white-space:nowrap">{b} sq ft</td></tr>' for i, (a, b) in enumerate(rows))
    permit = (f"Trakheesi permit {FE_PERMIT}" if FE_PERMIT else "Dubai Land Department advertising permit (scan the QR to verify)")
    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow">Palm Jebel Ali · Frond E · Beach Collection</span><h1>Five-bedroom beach villa with a family room and roof terrace.</h1>
  <p class="lead">Crystal Springs design (Type O), G+2. Built-up area 8,465 sq ft on a 7,563 sq ft plot. Off-plan resale on the Nakheel payment plan, with 45% already paid and the balance due to completion.</p>
  <div class="price" style="font:500 clamp(34px,4.4vw,52px)/1.1 var(--serif);color:var(--gold);margin:18px 0 4px">AED {FE_PRICE:,}</div>
  <p class="small" style="margin:0 0 18px">AED 3,000,000 discount from cost</p>
  <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp Mark</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div></div>
 <figure class="reveal" style="margin:0;display:flex;justify-content:center"><video src="/video/pja-frond-e-beach-villa-reel.mp4" poster="/images/pja-frond-e-reel-poster.jpg" autoplay muted loop playsinline controls preload="metadata" aria-label="Video walkthrough of the Palm Jebel Ali Frond E Crystal Springs beach villa" style="display:block;width:100%;max-width:400px;aspect-ratio:9/16;object-fit:cover;background:#111"></video></figure>
</div></section>

<section class="sec-dark"><div class="wrap">
 <div class="kpis reveal light"><div><b>5 + family</b><span>Bedrooms, plus roof lounge and terrace</span></div><div><b>8,465 sq ft</b><span>Built-up area · plot 7,563 sq ft</span></div><div><b>45% paid</b><span>Balance on the Nakheel plan to completion</span></div></div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Floor plan</span><h2>Crystal Springs, floor by floor.</h2>
 <p class="lead">Areas from Nakheel's floor plan for the Type O design. Confirm against the SPA before an offer.</p></div>
 <div class="aerials"><figure class="reveal"><div style="background:#fff">{img("pja-crystal-springs-floor-plan.webp", "Nakheel floor plan of the Crystal Springs Type O villa, Palm Jebel Ali").replace("<img ", '<img style="display:block;width:100%;height:auto" ')}</div></figure>
 <div class="reveal"><table class="cmp" style="width:100%">{tbl}</table>
 <p class="note">Buyer pays the asking price to the seller less the balance still due to Nakheel, takes over the remaining instalments, and pays 4% DLD plus Nakheel transfer fees. Ask Mark for the exact payment schedule.</p></div></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Gallery</span><h2>Inside the design.</h2></div>
 <div class="aerials">{g}</div>
</div></section>

<section class="sec-dark"><div class="wrap narrow center reveal">
 <span class="eyebrow">Viewing and documents</span><h2>Get the floor plan, payment schedule and next steps.</h2>
 <p class="lead" style="margin:0 auto">Mark replies on WhatsApp with the full numbers. Proof of funds is requested before an offer.</p>
 <div class="btns" style="justify-content:center"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp Mark</a></div>
 <div style="margin:30px auto 0;max-width:180px;background:#fff;padding:10px">{img("pja-frond-e-crystal-springs-permit-qr.png", "Dubai Land Department advertising permit QR code for this listing").replace("<img ", '<img style="display:block;width:100%;height:auto" ')}</div>
 <p class="small" style="margin-top:10px">{permit} · Mark Darsy · BRN {BRN}</p>
</div></section>
{continue_links([("/beach-collection-resale", "Beach Collection design library"), ("/palm-jebel-ali-fronds/frond-e", "About Frond E"), ("/dubai-property-atlas", "All listed villas")])}
'''
    return page("/palm-jebel-ali-frond-e-beach-villa", f"Palm Jebel Ali Frond E Beach Villa for Sale | 5 Bed | AED {FE_PRICE/1e6:.3g}M",
                "Five-bedroom + family room Beach Collection villa on Palm Jebel Ali Frond E: Crystal Springs design, 8,465 sq ft BUA, 7,563 sq ft plot, 45% paid on the Nakheel plan. AED 19,699,000.",
                "pja-frond-e-crystal-springs-exterior-evening.webp", body, crumb="Frond E beach villa", parent=("/dubai-property-atlas", "Property Atlas"))

# ---------------------------------------------------------------- FROND J (new Nakheel Beach Collection release, Dec 2026)
FJ_ROUTE = "/palm-jebel-ali-fronds/frond-j"
FJ_CHECKED, FJ_CHECKED_TXT = "2026-12-13", "13 December 2026"
FJ_SRC = {
    "brochure": "https://dubaiholding.box.com/s/4yz59rpf6qstmgqxhazazlsc8ex2a4ca",
    "plans": "https://dubaiholding.box.com/s/615zfq9tj25p9my7lq3gd9ojrq6btlu4",
    "page": "https://www.palmjebelali.ae/beach-villas/beach-villas-frond-j",
    "eoi": "https://www.palmjebelali.ae/eoi/palm-jebel-ali-frond-j",
}
# name, Nakheel villa type, bedrooms, layout, architect,
# (GF, GF terrace/porch, FF, FF terraces, SF, SF terraces, covered garage, total BUA) sq ft, plot range sq ft, plot numbers on the Frond J masterplan
# Source: Nakheel "Palm Jebel Ali - Frond J - The Beach Collection" floor plans (PDF dated 25 Nov 2026) and brochure (11 Dec 2026)
FJ_DESIGNS = [
    ("Cyan Sky", "I", 6, "6 bedrooms, family room, show garage, roof lounge and terrace", "NAGA Architects",
     (2285.82, 0, 2750.07, 334.97, 1405.87, 475.98, 471.03, 7723.75), (7383.06, 7682.19), [3, 6, 13, 16, 19, 22, 29, 32]),
    ("Baia Luna", "M", 5, "5 bedrooms, family room, show garage, roof lounge and terrace", "WATG Architects",
     (2413.91, 98.06, 2794.31, 240.79, 1374.77, 734.85, 540.57, 8197.26), (7372.30, 7620.30), [1, 8, 15, 18, 25, 28]),
    ("Wave Crest", "P", 5, "5 bedrooms, family room, roof lounge and terrace", "LW Design",
     (2810.03, 24.54, 2664.39, 286.43, 1652.80, 392.56, 498.58, 8329.33), (7384.03, 7591.13), [2, 9, 12, 17, 31]),
    ("Ocean Whisper", "Q", 6, "6 bedrooms, family room, study, roof lounge and terrace", "SAOTA",
     (2779.35, 31.00, 2808.63, 581.90, 1320.84, 496.75, 539.27, 8557.74), (7383.71, 7620.41), [4, 7, 10, 21, 24, 27, 30]),
    ("Bluejay", "R", 6, "6 bedrooms, family room, roof lounge and terrace", "SAOTA",
     (2694.64, 0, 2694.74, 245.31, 1589.18, 519.04, 543.15, 8286.06), (7383.38, 7652.91), [5, 11, 14, 20, 23, 26, 33]),
]
# Launch adverts on Property Finder and Bayut, 13 Dec 2026, all marked off-plan / initial sale (developer stock offered by brokers):
# bedrooms -> (lowest, highest) asking price
FJ_ADS = {6: (26_000_000, 26_030_000), 5: (26_800_000, 26_810_000)}

def frond_j():
    S = stats()
    D = FJ_DESIGNS
    n = sum(len(d[7]) for d in D)
    bua_lo, bua_hi = min(d[5][7] for d in D), max(d[5][7] for d in D)
    plot_lo, plot_hi = min(d[6][0] for d in D), max(d[6][1] for d in D)
    ad_lo, ad_hi = min(v[0] for v in FJ_ADS.values()), max(v[1] for v in FJ_ADS.values())
    psf = [FJ_ADS[d[2]][i] / d[5][7] for d in D for i in (0, 1)]
    psf_lo, psf_hi = round(min(psf) / 10) * 10, round(max(psf) / 10) * 10
    rs = [l for l in LISTINGS if l[2] in (5, 6) and l[6]]
    rs_psf = median([round(l[4] / l[6]) for l in rs])
    rs_lo, rs_hi = min(l[4] for l in rs), max(l[4] for l in rs)
    msg = "Hello Mark, I am interested in Frond J at Palm Jebel Ali. Please send me the available villas, prices, payment plan and how Frond J compares with resale villas on other fronds."
    msg_own = "Hello Mark, I have a reservation or villa on Frond J at Palm Jebel Ali and would like to discuss my options."
    def f(v): return f"{v:,.2f}"
    def lazy(name, alt): return f'<img src="/images/{name}" alt="{esc(alt)}" loading="lazy" decoding="async">'

    facts = [
        ("What it is", f"A new Beach Collection release by Nakheel: {n} beachfront villas in five designs on Frond J."),
        ("Bedrooms", "Five or six bedrooms, every design with a family room and a roof lounge and terrace; G+2 with a lift."),
        ("Built-up area", f"{bua_lo:,.0f} to {bua_hi:,.0f} sq ft, including terraces and covered garage."),
        ("Plot sizes", f"{plot_lo:,.0f} to {plot_hi:,.0f} sq ft."),
        ("Architects", "NAGA Architects, WATG, LW Design and SAOTA."),
        ("Where it sits", "On the left side of the palm near the crown, between Fronds I and K."),
        ("Sales status", "Sold through an expression of interest with an AED 50,000 deposit. The development is still being registered with the Dubai authorities, and an expression of interest cannot be transferred."),
        ("Asking prices", f"Frond J villas are advertised at {m(ad_lo)}–{m(ad_hi)} as off-plan initial sale."),
        ("Payment plan", "<b>Not yet published by Nakheel.</b> A 70/30 plan is being quoted in the market; confirm it with the booking form."),
        ("Handover", "<b>Not yet published by Nakheel for Frond J.</b> December 2028 to December 2029 is being quoted but is unconfirmed. Nakheel's late 2026 to 2027 handover guidance covers Fronds A–F and K–P."),
        ("Construction", "Frond J is not yet part of Nakheel's construction updates, which report on Fronds A–F and K–P."),
    ]
    fact_rows = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a, b in facts)

    cards = ""
    for name, typ, beds, lay, arch_, a, (plo, phi), ps in D:
        s = slug(name)
        floors = [("Ground floor", a[0]), ("Ground floor terrace / porch", a[1]), ("First floor", a[2]), ("First floor terraces", a[3]),
                  ("Second floor", a[4]), ("Second floor terraces", a[5]), ("Covered garage", a[6])]
        frows = "".join(f'<tr><td>{k}</td><td style="text-align:right;white-space:nowrap">{f(v)} sq ft</td></tr>' for k, v in floors if v)
        frows += f'<tr style="font-weight:600"><td>Total built-up area</td><td style="text-align:right;white-space:nowrap">{f(a[7])} sq ft</td></tr>'
        cards += f'''<article class="card reveal fj-design" id="{s}">
 <div class="ph">{lazy(f"pja-frond-j-{s}-beach-side.webp", f"Developer CGI: {name} villa on Frond J, Palm Jebel Ali, seen from the beach")}</div>
 <div class="fj-body"><span class="eyebrow">Villa {typ} · {len(ps)} of {n} plots</span><h3>{name}</h3>
 <p>{lay}. Architect: {arch_}.</p>
 <p class="fj-nums"><span><b>{a[7]:,.0f}</b> sq ft built-up</span><span><b>{plo:,.0f}–{phi:,.0f}</b> sq ft plot</span></p>
 <details class="more"><summary>Floor plan and areas</summary>
 <table class="fj-area">{frows}</table>
 <p class="small">Plot numbers on the Frond J masterplan: {", ".join(f"{typ}{p:03d}" for p in ps)}.</p>
 <a href="/images/pja-frond-j-{s}-floor-plan.webp" target="_blank" rel="noopener">{lazy(f"pja-frond-j-{s}-floor-plan.webp", f"Nakheel floor plan of the {name} villa (Beach Villa {typ}), Frond J")}</a>
 <p class="small">Tap the plan to open it full size.</p></details></div>
</article>'''

    design_rows = "".join(
        f'<tr><td><a href="#{slug(d[0])}"><b>{d[0]}</b></a><br><span class="small">Villa {d[1]}</span></td><td>{d[2]}</td><td>{d[4]}</td>'
        f'<td>{d[5][7]:,.0f} sq ft</td><td>{d[6][0]:,.0f}–{d[6][1]:,.0f} sq ft</td><td>{len(d[7])}</td></tr>' for d in D)

    plot_map = {p: d[1] for d in D for p in d[7]}
    def plot_row(nums): return "".join(f'<li class="fj-c fj-{plot_map[p].lower()}" title="Plot {plot_map[p]}{p:03d}">{plot_map[p]}{p:03d}</li>' for p in nums)
    legend = "".join(f'<li><i class="fj-sw fj-{d[1].lower()}"></i>{d[1]} · {d[0]} ({d[2]} bed)</li>' for d in D)

    same = []
    for d in D:
        for l in design_listings(d[0]):
            same.append((d[0], l))
    if same:
        same_rows = "".join(f'<tr><td><b>{nm}</b></td><td><a href="/palm-jebel-ali-fronds/frond-{l[1].lower()}">Frond {l[1]}</a></td><td>{l[2]}</td><td>AED {l[4]:,}</td></tr>'
                            for nm, l in sorted(same, key=lambda x: x[1][4]))
        same_html = f'''<h3 style="margin-top:34px">The same designs, already on resale</h3>
 <p>These villas use designs that are also released on Frond J, on fronds that are further along in construction.</p>
 <div class="table-wrap"><table><thead><tr><th>Design</th><th>Frond</th><th>Beds</th><th>Resale asking price</th></tr></thead><tbody>{same_rows}</tbody></table></div>'''
    else:
        same_html = ""

    fq = [
        ("What is Frond J at Palm Jebel Ali?",
         f"Frond J is a Palm Jebel Ali frond on the left side of the palm near the crown, between Fronds I and K. Nakheel's Frond J release is part of the Beach Collection: {n} beachfront villas in five designs (Cyan Sky, Baia Luna, Wave Crest, Ocean Whisper and Bluejay), with five or six bedrooms, {bua_lo:,.0f}–{bua_hi:,.0f} sq ft built-up on {plot_lo:,.0f}–{plot_hi:,.0f} sq ft plots."),
        ("How much is a villa on Frond J?",
         f"As of {FJ_CHECKED_TXT}, Frond J villas are advertised at {m(ad_lo)}–{m(ad_hi)}: six-bedroom villas at about AED 26.0M and five-bedroom villas at about AED 26.8M, marked as off-plan initial sale. That is roughly AED {psf_lo:,}–{psf_hi:,} per sq ft of Nakheel's built-up area. Nakheel has not published a Frond J price list."),
        ("When will Frond J be handed over?",
         "Nakheel has not published a handover date for Frond J. Portal data shows December 2028 or December 2029, which is unconfirmed. Nakheel's phased handover from late 2026 through 2027 refers to the villas on Fronds A–F and K–P."),
        ("What is the Frond J payment plan?",
         "Nakheel has not published the Frond J payment plan. Broker adverts mention a 70/30 plan and one portal shows 20/60/20. Nakheel's expression of interest requires an AED 50,000 deposit; the payment schedule is set in the booking form and SPA."),
        ("Can I buy a Frond J villa on resale?",
         "Not in the usual way yet. Frond J is at the expression of interest and booking stage, and an expression of interest cannot be transferred. A resale becomes possible once a buyer holds an SPA and Nakheel issues its no-objection certificate. Until then, resale villas on Fronds A–F and K–P are the alternative, often with earlier handover."),
        ("Which side of Frond J is sunrise or sunset?",
         "Like every frond, Frond J has two shores. On the Frond J masterplan, odd-numbered plots line one shore and even-numbered plots the other. Nakheel marks orientation as indicative, so check the compass direction on the plot plan of the exact villa."),
    ]

    body = f'''
<section class="phero"><div class="wrap phero-grid">
 <div class="reveal"><span class="eyebrow"><a href="/palm-jebel-ali-fronds" style="color:inherit">Fronds A–P</a> · New release · Checked {FJ_CHECKED_TXT}</span>
  <h1>Frond J, Palm Jebel Ali.</h1>
  <p class="lead">Nakheel's newest Beach Collection release: {n} beachfront villas in five designs, five and six bedrooms, {bua_lo:,.0f}–{bua_hi:,.0f} sq ft built-up on {plot_lo:,.0f}–{plot_hi:,.0f} sq ft plots. Everything confirmed so far, what is still unconfirmed, and how it compares with resale.</p>
  <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">WhatsApp Mark about Frond J</a><a class="btn btn-line" href="tel:{TEL}">Call {PHONE}</a></div></div>
 <figure class="reveal" style="margin:0"><div class="ph">{img("pja-frond-j-cyan-sky-beach-side.webp", "Developer CGI: Cyan Sky villa on Frond J, Palm Jebel Ali, from the beach", eager=True)}</div>
  <figcaption class="small" style="padding-top:10px">Cyan Sky, from the beach. Developer CGI.</figcaption></figure>
</div></section>

<section class="sec-dark"><div class="wrap">
 <div class="kpis reveal light"><div><b>{n} villas</b><span>Five designs on the Frond J masterplan</span></div><div><b>{bua_lo:,.0f}–{bua_hi:,.0f}</b><span>Sq ft built-up · plots {plot_lo:,.0f}–{plot_hi:,.0f} sq ft</span></div><div><b>{m(ad_lo)}–{m(ad_hi)}</b><span>Advertised launch prices, {FJ_CHECKED_TXT}</span></div></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">The facts</span><h2>What is confirmed, and what is not.</h2>
 <p class="lead">Where Nakheel has not yet published something, it says so.</p></div>
 <div class="table-wrap reveal"><table class="fj-facts"><thead><tr><th>Item</th><th>Frond J</th></tr></thead><tbody>{fact_rows}</tbody></table></div>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Masterplan</span><h2>{n} plots, two shores.</h2>
 <p class="lead">Nakheel's Frond J masterplan places the villas in two rows along the frond road. Odd-numbered plots line one shore, even-numbered plots the other, and each villa faces its own beach.</p></div>
 <div class="fj-mp reveal"><figure style="margin:0"><a href="/images/pja-frond-j-masterplan-plots.webp" target="_blank" rel="noopener">{lazy("pja-frond-j-masterplan-plots.webp", "Close-up of the Frond J plots on Nakheel's masterplan, numbered by villa type")}</a>
 <figcaption class="small" style="padding-top:10px">The {n} plots, close up.</figcaption></figure>
 <figure style="margin:0"><a href="/images/pja-frond-j-masterplan.webp" target="_blank" rel="noopener">{lazy("pja-frond-j-masterplan.webp", "Nakheel masterplan of Frond J, Palm Jebel Ali, with plot numbers by villa type")}</a>
 <figcaption class="small" style="padding-top:10px">The Frond J masterplan. Tap either image to open it full size.</figcaption></figure></div>
 <div class="reveal fj-plots">
  <div><span class="eyebrow">Even-numbered shore</span><ul>{plot_row(range(2, 33, 2))}</ul></div>
  <div><span class="eyebrow">Odd-numbered shore</span><ul>{plot_row(range(1, 34, 2))}</ul></div>
  <ul class="fj-legend">{legend}</ul>
 </div>
 <p class="note">Plot numbers and villa types as drawn on the masterplan. Nakheel states plans, areas and orientation are indicative and refers buyers to the SPA. Ask Mark which plots are still available and which way each faces.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Five designs</span><h2>The Frond J villas.</h2>
 <p class="lead">Areas from the Frond J floor plans. They can differ slightly from the same design on other fronds.</p></div>
 <div class="table-wrap reveal"><table><thead><tr><th>Design</th><th>Beds</th><th>Architect</th><th>Built-up</th><th>Plot</th><th>Plots</th></tr></thead><tbody>{design_rows}</tbody></table></div>
 <div class="fj-grid">{cards}<div class="card reveal fj-cta"><span class="eyebrow">Brochure, plans and availability</span><h3>Get the Frond J pack.</h3>
 <p>Mark sends Nakheel's Frond J brochure, floor plans, the plots still available and the latest prices, with a comparison against resale villas of the same design.</p>
 <div class="btns"><a class="btn btn-gold" href="{wa("Hello Mark, please send me the Frond J brochure, floor plans, available plots and prices.")}" target="_blank" rel="noopener">Request on WhatsApp</a></div></div></div>
 <p class="note">Images are developer CGIs and floor plans, shown for illustration. Swimming pools and landscaping are not included in Nakheel's specification and are the owner's responsibility.</p>
</div></section>

<section class="sec-cream"><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Prices</span><h2>Frond J launch prices against resale.</h2></div>
 <div class="g2" style="align-items:start">
  <div class="reveal"><div class="table-wrap"><table><thead><tr><th>Bedrooms</th><th>Advertised asking price</th></tr></thead><tbody>
   {"".join(f"<tr><td>{b} bedrooms</td><td>AED {lo:,} – {hi:,}</td></tr>" for b, (lo, hi) in sorted(FJ_ADS.items()))}
  </tbody></table></div>
  <p class="small">Advertised {FJ_CHECKED_TXT}, off-plan initial sale. That is about AED {psf_lo:,}–{psf_hi:,} per sq ft of built-up area.</p></div>
  <div class="reveal"><h3>Resale on the other fronds</h3>
  <p>Five- and six-bedroom resale villas in the <a href="/dubai-property-atlas">Property Atlas</a> ask {m(rs_lo)}–{m(rs_hi)}, a median of AED {rs_psf:,} per sq ft, on fronds Nakheel reports at an advanced construction stage. On a resale, part of the price is already paid to Nakheel and handover is closer.</p>
  <div class="btns"><a class="btn btn-line" href="/palm-jebel-ali-resale-cash-calculator">Work out the cash needed on a resale</a></div></div>
 </div>
 {same_html}
 <p class="note">Asking prices are advertised figures, not valuations or achieved sales. Launch prices, payment plan and availability are set by Nakheel and can change.</p>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Deciding</span><h2>Frond J or a resale villa?</h2></div>
 <div class="g3">
  <div class="card reveal"><h3>Newest release</h3><p>Frond J offers first choice of plot in a new release and the latest versions of five designs, with the developer payment plan from the start.</p></div>
  <div class="card reveal"><h3>Timing</h3><p>Frond J is at the expression of interest stage with no published handover date. Villas on Fronds A–F and K–P are under construction, with Nakheel guiding a phased handover from late 2026 through 2027.</p></div>
  <div class="card reveal"><h3>Up to three options</h3><p>Mark compares Frond J plots with resale villas of the same design on other fronds: position, outlook, price and the payments still due.</p></div>
 </div>
 <div class="btns"><a class="btn btn-gold" href="{wa(msg)}" target="_blank" rel="noopener">Compare Frond J with resale</a><a class="btn btn-line" href="/palm-jebel-ali-position-guide">Read the Position Guide</a></div>
</div></section>

<section class="sec-dark"><div class="wrap narrow center reveal">
 <span class="eyebrow">Frond J owners</span><h2>Reserved a villa on Frond J?</h2>
 <p class="lead" style="margin:0 auto">An expression of interest cannot be transferred. Once you hold an SPA, a resale needs Nakheel's no-objection certificate. Mark can review your position confidentially and tell you when and how a resale could work.</p>
 <div class="btns" style="justify-content:center"><a class="btn btn-gold" href="{wa(msg_own)}" target="_blank" rel="noopener">Speak to Mark in confidence</a><a class="btn btn-line" href="/sell-your-palm-jebel-ali-villa" style="color:inherit">Selling a villa</a></div>
</div></section>

<section><div class="wrap">
 <div class="sec-head reveal"><span class="eyebrow">Location</span><h2>Where Frond J sits.</h2></div>
 <div class="reveal">{frond_map(link=False, focus="J")}<p class="note center">Frond J is marked in gold, on the left side near the crown between Fronds I and K.</p></div>
 <p class="note">Palm Jebel Ali and Nakheel names and imagery remain their owners' property.</p> <nav class="names" aria-label="All fronds" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:10px">{"".join(f'<a href="/palm-jebel-ali-fronds/frond-{x.lower()}"{" aria-current=page" if x == "J" else ""}>{x}</a>' for x in FRONDS_NAV)}</nav>
</div></section>
<!--FAQ-->
{cta_band("Looking at Frond J?", "Tell Mark your budget, bedrooms and preferred shore. You receive up to three options, Frond J plots and resale villas, compared on position, design and payments.", msg)}
'''
    return page(FJ_ROUTE, f"Frond J Palm Jebel Ali: {n} Beach Villas, Floor Plans & Prices | Mark Darsy",
                f"Frond J Palm Jebel Ali: Nakheel's new Beach Collection release of {n} villas in five designs, 5–6 bedrooms, {bua_lo:,.0f}–{bua_hi:,.0f} sq ft. Floor plans, masterplan, advertised prices and what is unconfirmed.",
                "pja-frond-j-cyan-sky-beach-side.webp", body, faq=fq, crumb="Frond J", parent=("/palm-jebel-ali-fronds", "Fronds A–P"))


ROUTES = ["/", "/palm-jebel-ali-3d-map", "/dubai-property-atlas", "/palm-jebel-ali-resale-cash-calculator", "/palm-jebel-ali-beach-vs-coral-resale-prices", "/palm-jebel-ali-fronds", "/beach-collection-resale", "/coral-collection-resale",
          "/palm-jebel-ali-villa-prices", "/palm-jebel-ali-position-guide", "/sell-your-palm-jebel-ali-villa", "/palm-jebel-ali-resale-guide",
          "/about-mark-darsy", "/privacy", "/palm-jebel-ali-master-plan",
          "/palm-jebel-ali-beachfront-villas", "/palm-jebel-ali-vs-palm-jumeirah", "/dubai-prime-villa-market-report", "/nakheel-palm-jebel-ali", "/palm-jebel-ali-construction-update", "/palm-jebel-ali-brochure-floor-plans",
          "/palm-jebel-ali-fronds/frond-a", "/palm-jebel-ali-fronds/frond-b", "/palm-jebel-ali-fronds/frond-c",
          "/palm-jebel-ali-fronds/frond-d", "/palm-jebel-ali-fronds/frond-e", "/palm-jebel-ali-fronds/frond-f",
          "/palm-jebel-ali-fronds/frond-k", "/palm-jebel-ali-fronds/frond-l", "/palm-jebel-ali-fronds/frond-m",
          "/palm-jebel-ali-fronds/frond-n", "/palm-jebel-ali-fronds/frond-o", "/palm-jebel-ali-fronds/frond-p", "/palm-jebel-ali-frond-e-beach-villa", FJ_ROUTE]

if __name__ == "__main__":
    write("/", home()); write("/beach-collection-resale", beach()); write("/coral-collection-resale", coral())
    write("/dubai-property-atlas", atlas()); write("/palm-jebel-ali-fronds", fronds()); write("/palm-jebel-ali-position-guide", position())
    write("/sell-your-palm-jebel-ali-villa", sell()); write("/palm-jebel-ali-resale-guide", guide()); write("/privacy", privacy())
    write("/palm-jebel-ali-villa-prices", prices()); write("/palm-jebel-ali-resale-cash-calculator", cash_needed()); write("/palm-jebel-ali-beach-vs-coral-resale-prices", beach_vs_coral()); write("/about-mark-darsy", about())
    write("/palm-jebel-ali-master-plan", master_plan()); write("/palm-jebel-ali-frond-e-beach-villa", frond_e())
    write("/palm-jebel-ali-beachfront-villas", beachfront()); write("/palm-jebel-ali-vs-palm-jumeirah", vs_jumeirah()); write("/dubai-prime-villa-market-report", market_report()); write("/nakheel-palm-jebel-ali", nakheel_pja()); write("/palm-jebel-ali-construction-update", construction()); write(KIT, toolkit())
    for f in FRONDS_ALL: write(f"/palm-jebel-ali-fronds/frond-{f.lower()}", frond_page(f))
    write(FJ_ROUTE, frond_j())
    write(MAP3D, map3d_page())
    os.makedirs(os.path.join(OUT, "map3d"), exist_ok=True)
    with open(os.path.join(OUT, "map3d", "config.json"), "w", encoding="utf-8") as f: json.dump(map3d_config(), f, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(OUT, "404.html"), "w") as f: f.write(notfound())
    for src, to in [("/dubai-property-atlas/designs/coral-dune", "/coral-collection-resale#coral-dune"),
                    ("/dubai-property-atlas/designs/sunset-mirage", "/coral-collection-resale#sunset-mirage"),
                    ("/dubai-property-atlas/communities/palm-jebel-ali", "/palm-jebel-ali-position-guide")]:
        write(src, redirect(to))
    ai_bots = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User",
               "ClaudeBot", "Claude-User", "Claude-SearchBot", "Applebot", "Applebot-Extended", "DuckAssistBot", "Meta-ExternalAgent", "Amazonbot", "CCBot"]
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("# Search engines and AI assistants are welcome to read and cite this site.\n"
                + "".join(f"User-agent: {b}\n" for b in ai_bots) + "Allow: /\n\nUser-agent: *\nAllow: /\n\n"
                + f"Sitemap: {SITE}/sitemap.xml\n")
    sm = "".join(f"<url><loc>{SITE}{r}</loc><lastmod>{FJ_CHECKED if r == FJ_ROUTE else UPDATED}</lastmod><changefreq>{'weekly' if r in ('/', '/dubai-property-atlas', '/palm-jebel-ali-villa-prices', '/palm-jebel-ali-fronds') else 'monthly'}</changefreq><priority>{'1.0' if r == '/' else '0.3' if r == '/privacy' else '0.8'}</priority></url>" for r in ROUTES)
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    with open(os.path.join(OUT, f"{INDEXNOW_KEY}.txt"), "w") as f: f.write(INDEXNOW_KEY)
    with open(os.path.join(OUT, "googleb71c4d8f29254c1a.html"), "w") as f: f.write("google-site-verification: googleb71c4d8f29254c1a.html")
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f: f.write(llms())
    with open(os.path.join(OUT, "llms-full.txt"), "w", encoding="utf-8") as f: f.write(llms(full=True))
    if os.environ.get("CUSTOM_DOMAIN"):
        with open(os.path.join(OUT, "CNAME"), "w") as f: f.write(os.environ["CUSTOM_DOMAIN"] + "\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#1D1B18"/><rect x="5" y="5" width="54" height="54" fill="none" stroke="#A9874F" stroke-width="2"/><text x="32" y="41" text-anchor="middle" font-family="Georgia,serif" font-size="24" fill="#F3ECDF">MD</text></svg>')
    # GitHub Pages serves each page at /route/ and 301-redirects /route, so canonical URLs, sitemap and links use the slash form
    import glob
    slash = re.compile("(" + "|".join(re.escape(r) for r in sorted(ROUTES, key=len, reverse=True) if r != "/") + r")(?=[\"#?<)\s'|])")
    for fp in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True) + [os.path.join(OUT, n) for n in ("sitemap.xml", "llms.txt", "llms-full.txt")]:
        t = open(fp, encoding="utf-8").read()
        open(fp, "w", encoding="utf-8").write(slash.sub(r"\1/", t))
    base = os.environ.get("BASE_PATH", "").rstrip("/")
    if base:  # preview under a sub-path (e.g. github.io/MarkDarsy)
        import glob
        for fp in glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True) + [os.path.join(OUT, "assets", "site.css")]:
            t = open(fp, encoding="utf-8").read()
            for a in ('href="/', 'src="/', 'poster="/', 'url(/', 'url=/', 'replace("/', 'action="/'):
                t = t.replace(a + "/", a.replace("/", "\x00") + "/").replace(a, a[:-1] + base + "/").replace(a.replace("/", "\x00") + "/", a + "/")
            open(fp, "w", encoding="utf-8").write(t)
    print("built", PSF_MIN, PSF_MAX, "base=" + (base or "/"))
