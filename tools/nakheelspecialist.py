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

# Palm Springs Phase 2 (Nakheel broker toolkit, 4 Dec 2026). Facts only from Nakheel's Phase 2 brochure,
# master plan and EOI form. Prices, payment plan and handover are not in the toolkit, so none are shown.
PALM_SPRINGS = dict(
    slug="palm-springs", name="Palm Springs Phase 2", short="Palm Springs",
    title="Palm Springs Phase 2 by Nakheel | Villas & Townhouses | Mark Darsy, Nakheel Specialist",
    desc="Palm Springs Phase 2 by Nakheel: 4 and 5-bed Rancho villas and 3 and 4-bed Aliso townhouses next to Palm Jebel Ali. EOI now open. Ask Mark Darsy (BRN 52456) for floor plans, prices and payment plan.",
    eyebrow="Nakheel · Palm Springs, Dubai · Phase 2",
    h1="Palm Springs Phase 2.<br><em>Villas and townhouses by Nakheel.</em>",
    hero="palm-springs-rancho-villa.webp",
    hero_alt="Palm Springs 5-bedroom Rancho villa, Nakheel render",
    facts=[("Phase 2", "EOI now open"), ("3–5", "bedrooms, villas and townhouses"), ("14 min", "to Palm Jebel Ali (Nakheel figure)"), ("3", "lifestyle hubs: park, country club, racquet club")],
    about_h="Nakheel's new green community, a short drive from Palm Jebel Ali.",
    about=("Palm Springs is a Nakheel master community of contemporary villas and townhouses set around Canyon Park, a continuous landscape of streams, ponds, waterfalls and small sandy beaches. "
           "Phase 2 covers the Rancho Three villa cluster and the Aliso Three to Seven townhouse clusters. "
           "Thousand Palms Country Club adds a beach-style pool, kids' pool, splash pad, restaurants and a gym, and Silver Spur Racquet Club adds courts, a gym and a pool. "
           "Nakheel gives about 14 minutes to Palm Jebel Ali, 23 minutes to Al Maktoum International Airport (DWC) and 25 minutes to Palm Jumeirah."),
    units=[("Rancho villas", "4 and 5 bedrooms", "Detached G+2 villas with private gardens, courtyards and pools, en-suite bedrooms."),
           ("Aliso townhouses", "4 bedrooms", "G+1 and G+2 layouts in 4-plex and 6-plex clusters, private gardens."),
           ("Aliso townhouses", "3 bedrooms", "G+1 family townhouses on walkable streets near the parks.")],
    gallery=[("palm-springs-villas-pool.webp", "Palm Springs villas around the community pool, Nakheel render"),
             ("palm-springs-villa-living.webp", "Palm Springs 5-bedroom villa living and dining, Nakheel render"),
             ("palm-springs-aliso-townhouses.webp", "Palm Springs Aliso townhouses, Nakheel render"),
             ("palm-springs-canyon-park.webp", "Canyon Park waterways, Nakheel render"),
             ("palm-springs-country-club.webp", "Thousand Palms Country Club pool, Nakheel render"),
             ("palm-springs-townhouse-pool.webp", "Palm Springs townhouse community pool, Nakheel render")],
    split=("palm-springs-phase-2-masterplan.webp", "Palm Springs Phase 2 master plan: Rancho Three villas and Aliso Three to Seven townhouses, Nakheel"),
    types=["3-bed townhouse", "4-bed townhouse", "4-bed Rancho villa", "5-bed Rancho villa", "Not sure yet"],
    budgets=["Under AED 4M", "AED 4M – 6M", "AED 6M – 8M", "AED 8M – 10M", "AED 10M+"],
    owner_h="Own a home in a Nakheel community?",
    creds=None,
    img_note="Images are Nakheel's Palm Springs Phase 2 renders and master plan, conceptual only. Unit mix, prices and payment terms are set by Nakheel in the booking form.",
)
COMMUNITIES = [
    ("Palm Jebel Ali", "5–7 bed villas", "Frond villas and beachfront homes. Resale from original owners and new releases.", "/palm-jebel-ali/"),
    ("Palm Springs", "Phase 2 · EOI open", "New Nakheel villas and townhouses, 3 to 5 bedrooms, next to Palm Jebel Ali.", "/palm-springs/"),
    ("Palm Jumeirah", "Villas on the fronds", "Garden Homes, Signature Villas and frond villas with private beach."),
    ("Jebel Ali Village", "Villas", "Family villas in the redeveloped Jebel Ali Village."),
    ("Jumeirah Park", "3–5 bed villas", "Large-plot family villas in gated clusters."),
    ("Jumeirah Islands", "Villas on islands", "Villas around lakes, grouped on themed islands."),
    ("Al Furjan", "Villas & townhouses", "Family townhouses and villas near Discovery Gardens and the Metro."),
]

V.NAV = [("/palm-jebel-ali/", "Palm Jebel Ali"), ("/palm-springs/", "Palm Springs"), ("/#communities", "Communities"), ("/#owners", "Owners")]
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
        facts=[("7", "Nakheel communities covered"), ("3–7", "bedrooms"), ("Free", "valuation for owners"), ("BRN", "52456, RERA-registered broker")],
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
            ("/palm-jebel-ali/", V.site_page(PJA, "/palm-jebel-ali/", [("/", "Home")])),
            ("/palm-springs/", V.site_page(PALM_SPRINGS, "/palm-springs/", [("/", "Home")]))]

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
