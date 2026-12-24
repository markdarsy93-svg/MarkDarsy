#!/usr/bin/env python3
"""Writes the 3D map card data for dubaipalmresale.com and findyourproperty.ae, and adds the map to the FindYourProperty pages.

Run from the folder that holds the three repos, after any FindYourProperty rebuild:
    python3 markdarsy/tools/map3d/sites.py
Safe to run again: the map block in the pages is replaced, not repeated.
Card facts come only from what each site already publishes, plus frond sizes in gen.py (Property Monitor, 4 Dec 2026).
"""
import json, os, re, sys
from collections import Counter
from urllib.parse import quote

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "..", ".."))
DPR, FYP = os.path.join(ROOT, "dubaipalmresale"), os.path.join(ROOT, "findyourproperty")
V = "1"
WA = "https://wa.me/971585414999?text="
# centre x, centre y, width in metres inside the satellite photo (tools/map3d data folder "dubai")
AT = {"palm-jumeirah": [27010, 19854, 6200], "jumeirah-islands": [28988, 26451, 2800], "jumeirah-park": [28923, 27524, 3400],
      "jebel-ali-village": [24966, 29021, 2800], "district-one": [41400, 14561, 3200], "nad-al-sheba-gardens": [44588, 17648, 2800],
      "opal-gardens": [47747, 19050, 2800], "dubai-hills-estate": [39249, 21125, 5600], "damac-lagoons": [37298, 31513, 3600],
      "athlon": [44478, 26454, 2800], "the-acres": [43051, 27543, 2800], "al-furjan": [28130, 30117, 3000], "palm-jebel-ali": [11852, 31879, 7000]}
CRED = {"dubai": "Contains modified Copernicus Sentinel data (2026) · © OpenStreetMap contributors, Overture Maps Foundation",
        "pja": "Based on Nakheel's official aerial image. Villa shapes are simplified."}
SIZES = eval(re.search(r"FROND_SIZES = (\{.*?\n\})", open(os.path.join(ROOT, "markdarsy", "gen.py"), encoding="utf-8").read(), re.S).group(1))
AR_T = {"day": "نهار", "sunset": "غروب", "night": "ليل", "all": "كل دبي", "fly": "جولة فوق السعفة", "zin": "تكبير", "zout": "تصغير", "spin": "دوران 360°",
        "north": "اتجاه الشمال", "full": "ملء الشاشة", "close": "إغلاق", "load": "جارٍ تحميل الخريطة", "hint": "اسحب للدوران · قرّب بإصبعين · اضغط على اسم المجتمع",
        "hintd": "اسحب للدوران والإمالة · اضغط على اسم المجتمع", "frond": "السعفة", "err": "تعذر تحميل الخريطة على هذا الجهاز."}


def fronds(ar=False, site=""):
    out = {}
    for f in "ABCDEFGHIJKLMNOP":
        msg = f"مرحباً مارك، أود معرفة الفلل المتاحة على السعفة {f} في نخلة جبل علي." if ar else f"Hello Mark, I am looking at Frond {f} on the Palm Jebel Ali 3D map{site}. Please send me the current options."
        c = {"links": [{"t": "واتساب" if ar else "Ask on WhatsApp", "wa": 1, "href": WA + quote(msg)}]}
        if f in SIZES:
            n, beds, bua = SIZES[f]
            if ar:
                c["rows"] = [["عدد الفلل", n], ["غرف النوم", beds.replace("to", "–")], ["مساحة البناء (قدم مربع)", bua.replace("to", "–")]]
                c["note"] = "المصدر: Property Monitor، 4 ديسمبر 2026."
            else:
                c["rows"] = [["Villas on this frond", n], ["Bedrooms", beds], ["Built-up area", bua + " sq ft"]]
                c["note"] = "Sizes: Property Monitor, 4 Dec 2026."
        else:
            c["sub"] = "اسأل مارك عن آخر المستجدات على هذه السعفة." if ar else ("New Nakheel release." if f == "J" else "Ask Mark for the latest on this frond.")
        out[f] = c
    return out


def save(path, cfg):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(cfg, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))


def dpr():
    homes = json.load(open(os.path.join(DPR, "app/data/available-homes.json")))["homes"]
    n = Counter(h["community"] for h in homes)
    notes = dict(re.findall(r'\{ name: "([^"]+)".*?note: "([^"]+)"', open(os.path.join(DPR, "app/villa-community-data.ts"), encoding="utf-8").read()))
    dev = {"nad-al-sheba-gardens": "Meraas", "the-acres": "Meraas", "district-one": "Meydan", "opal-gardens": "Meydan"}
    href = {"palm-jumeirah": "/buy?community=Palm%20Jumeirah", "jumeirah-islands": "/buy?community=Jumeirah%20Islands"}
    places = []
    for k in ["palm-jebel-ali", "palm-jumeirah", "jumeirah-islands", "jumeirah-park", "jebel-ali-village", "al-furjan", "nad-al-sheba-gardens", "district-one", "opal-gardens", "the-acres"]:
        name = k.replace("-", " ").title()
        p = {"id": k, "title": name, "at": AT[k], "sub": notes[name], "rows": [["Developer", dev.get(k, "Nakheel")]]}
        if n[name]:
            p["rows"].append(["Homes for sale with Mark", n[name]])
            p["tag"] = n[name]
        p["links"] = [{"t": "View community", "href": href.get(k, "/dubai-villa-communities")},
                      {"t": "Ask on WhatsApp", "wa": 1, "href": WA + quote(f"Hello Mark, please send me the best current opportunities in {name}.")}]
        if k == "palm-jebel-ali": p.update(go="pja", hot=1)
        places.append(p)
    save(os.path.join(DPR, "public/map3d/config.json"), {"start": "dubai", "places": places, "fronds": fronds(), "t": {"fly": "Fly along the frond"}, "credits": CRED})


def block(ar, up, pja=False):
    cfg = f"{up}map3d/config-{'ar' if ar else 'en'}.json?v={V}"
    if pja:
        h, p = ("نخلة جبل علي ثلاثية الأبعاد", "لفّ الجزيرة 360 درجة واضغط على أي سعفة لمعرفة عدد الفلل ومساحاتها.") if ar else ("Palm Jebel Ali in 3D", "Turn the island through 360° and tap a frond to see its villas and sizes.")
    else:
        h, p = ("مجتمعات الفلل على خريطة ثلاثية الأبعاد", "لفّ الخريطة 360 درجة واضغط على أي مجتمع لتصل إليه وترى الأسعار والمنازل المعروضة.") if ar else ("See every villa community in 3D", "Turn Dubai through 360° and tap a community to fly in, with its price guide and homes for sale.")
    alt = ("خريطة ثلاثية الأبعاد" if ar else "3D map of " + ("Palm Jebel Ali" if pja else "Dubai villa communities"))
    return (f'<!--map3d--><section id="map-3d"><div class="w"><h2 style="margin:0">{h}</h2><p class="mute" style="margin:6px 0 16px">{p}</p>'
            f'<div data-map3d="{cfg}"{" data-start=pja" if pja else ""} style="height:clamp(480px,74vh,700px);border-radius:var(--r);overflow:hidden;background:#cfdfe8;--m3d-gold:#8a6420">'
            f'<img src="{up}map3d/poster-{"pja" if pja else "dubai"}.webp" width="1600" height="900" alt="{alt}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block"></div></div></section>'
            f'<script type="module" src="{up}map3d/load.js?v={V}"></script><!--/map3d-->')


def fyp():
    buy = open(os.path.join(FYP, "buy/index.html"), encoding="utf-8").read()
    n = Counter(c for c, t in re.findall(r'<a class="lc"[^>]*data-c="([^"]+)" data-t="([^"]+)"', buy) if t != "Apartment")
    for ar in (False, True):
        base = "ar/" if ar else ""
        page = open(os.path.join(FYP, base, "communities/index.html"), encoding="utf-8").read()
        places = []
        for k, name, sub, guide in re.findall(r'<a class="cc" href="[^"]*communities/([a-z-]+)/".*?<h3[^>]*>(.*?)</h3><small>(.*?)</small><div class="gd">(.*?)</div>', page, re.S):
            msg = f"مرحباً مارك، أبحث عن فيلا في {name}." if ar else f"Hello Mark, I am looking for a villa in {name}. Please send me the current options."
            p = {"id": k, "title": name, "at": AT[k], "sub": sub, "rows": []}
            if ":" in guide:
                a, b = guide.split(":", 1)
                p["rows"].append([a.strip(), b.strip()])
            if n[k]:
                p["rows"].append(["منازل للبيع هنا" if ar else "Homes for sale here", n[k]])
                p["tag"] = n[k]
            p["links"] = [{"t": "صفحة المجتمع" if ar else "Community guide", "href": f"/{base}communities/{k}/"}]
            if n[k]: p["links"].append({"t": "المنازل" if ar else "See homes", "href": f"/{base}buy/?c={k}"})
            p["links"].append({"t": "واتساب" if ar else "WhatsApp", "wa": 1, "href": WA + quote(msg)})
            if k == "palm-jebel-ali": p.update(go="pja", hot=1)
            places.append(p)
        save(os.path.join(FYP, "map3d", f"config-{'ar' if ar else 'en'}.json"), {"start": "dubai", "places": places, "fronds": fronds(ar), "rtl": ar, "t": AR_T if ar else {"fly": "Fly along the frond"}, "credits": CRED})
        for path, up, pja in ((base + "index.html", "../" if ar else "", False), (base + "communities/palm-jebel-ali/index.html", "../../../" if ar else "../../", True)):
            fp = os.path.join(FYP, path)
            s = re.sub(r"<!--map3d-->.*?<!--/map3d-->", "", open(fp, encoding="utf-8").read(), flags=re.S)
            i = s.index("</section>", s.index("<main")) + len("</section>")
            open(fp, "w", encoding="utf-8").write(s[:i] + block(ar, up, pja) + s[i:])


dpr(); fyp()
print("3D map data written")
