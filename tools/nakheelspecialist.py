#!/usr/bin/env python3
"""Mark Darsy, Nakheel Specialist: draft site for nakheelspecialist.ae (Mark, 2 Dec 2026).

Nakheel communities only, matching the "Mark Darsy Nakheel Specialist" Facebook page.
Reuses the landing-page template (tools/landing.py) and the Villa Specialist builder.

  python3 tools/nakheelspecialist.py                 -> nakheel-specialist/
  python3 tools/nakheelspecialist.py --preview DIR   -> self-contained single pages for review

DOMAIN is set; LIVE stays False (noindex) until Mark buys the domain and approves going live.
The site states it is independent and not run by Nakheel (trademark caution).
"""
import copy, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import landing as L
import villaspecialist as V

DOMAIN = "nakheelspecialist.ae"
LIVE = False
OUT = os.path.join(V.ROOT, "nakheel-specialist")
PJA = next(p for p in L.PAGES if p["slug"] == "palm-jebel-ali")
DISCLAIMER = ("Mark Darsy is an independent RERA-registered broker (BRN 52456). This site is not owned, run, "
              "affiliated with or endorsed by Nakheel. Nakheel is a trademark of its owner, used only to describe the communities covered.")

WA_ONLY = "#enquire"
COMMUNITIES = [
    ("Palm Jebel Ali", "5–7 bed villas", "Frond villas and beachfront homes. Resale from original owners and new releases.", "/palm-jebel-ali/"),
    ("Palm Jumeirah", "Villas on the fronds", "Garden Homes, Signature Villas and frond villas with private beach."),
    ("Jebel Ali Village", "Villas", "Family villas in the redeveloped Jebel Ali Village."),
    ("Jumeirah Park", "3–5 bed villas", "Large-plot family villas in gated clusters."),
    ("Jumeirah Islands", "Villas on islands", "Villas around lakes, grouped on themed islands."),
    ("Al Furjan", "Villas & townhouses", "Family townhouses and villas near Discovery Gardens and the Metro."),
]

V.NAV = [("/palm-jebel-ali/", "Palm Jebel Ali"), ("/#communities", "Communities"), ("/#owners", "Owners")]
V.LIVE = LIVE
V.DOMAIN = DOMAIN
_base_render = V.render

def home_page():
    p = copy.deepcopy(PJA)
    p.update(
        slug="", name="Nakheel villas", short="Nakheel villas",
        title="Mark Darsy, Nakheel Specialist | Nakheel Villas for Sale & Resale",
        desc="Mark Darsy (BRN 52456), independent broker focused on Nakheel villa communities: Palm Jebel Ali, Palm Jumeirah, Jebel Ali Village, Jumeirah Park. Floor plans and prices on WhatsApp. Free valuation for owners.",
        eyebrow="Mark Darsy · Nakheel Specialist · Dubai",
        h1="Nakheel villas.<br><em>Buy, sell or reinvest.</em>",
        facts=[("6", "Nakheel communities covered"), ("3–7", "bedrooms"), ("Free", "valuation for owners"), ("BRN", "52456, RERA-registered broker")],
        about_h="One specialist for Nakheel villas, from first call to transfer.",
        about=("Mark Darsy focuses only on Nakheel villa communities, led by Palm Jebel Ali. "
               "Buyers get the brochure, floor plans, prices and payment plan on WhatsApp, with honest advice on position and value. "
               "Owners get a free valuation and a free premium listing to sell, rent out, or sell and reinvest."),
        units=COMMUNITIES, no_pack=True, units_eyebrow="Communities", units_h="Choose your <em>Nakheel community</em>.",
        types=["Townhouse", "3-bed villa", "4-bed villa", "5-bed villa", "6-bed+ villa", "Not sure yet"],
        budgets=["Under AED 5M", "AED 5M – 10M", "AED 10M – 20M", "AED 20M – 50M", "AED 50M+"],
        owner_h="Own a villa in a Nakheel community?",
    )
    p.pop("links", None)
    return p

def pages():
    return [("/", V.site_page(home_page(), "/")),
            ("/palm-jebel-ali/", V.site_page(PJA, "/palm-jebel-ali/", [("/", "Home")]))]

def render(q, inline):
    out = _base_render(q, inline)
    out = re.sub(r"[^<>.]{0,120}is developed by its master developer; this page is not affiliated with or endorsed by the developer\.", DISCLAIMER, out)
    out = out.replace("Mark Darsy, Villa Specialist", "Mark Darsy, Nakheel Specialist").replace("Villa Specialist · BRN", "Nakheel Specialist · BRN")
    out = out.replace('<span class="eyebrow">Communities</span>', '<span class="eyebrow" id="communities">Communities</span>', 1)
    return out

def build_site():
    V.OUT = OUT
    V.pages = pages
    V.render = render
    V.build_site()
    if not LIVE and os.path.exists(os.path.join(OUT, "sitemap.xml")):
        os.remove(os.path.join(OUT, "sitemap.xml"))  # no sitemap while pages are noindex
    priv = os.path.join(OUT, "privacy", "index.html")
    with open(priv, encoding="utf-8") as f: t = f.read()
    with open(priv, "w", encoding="utf-8") as f: f.write(t.replace("Villa Specialist", "Nakheel Specialist"))

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--preview":
        d = sys.argv[2]; os.makedirs(d, exist_ok=True)
        for path, q in pages():
            name = (path.strip("/").replace("/", "-") or "home") + ".html"
            with open(os.path.join(d, name), "w", encoding="utf-8") as f: f.write(render(q, inline=True))
            print("preview", name)
    else:
        build_site()
