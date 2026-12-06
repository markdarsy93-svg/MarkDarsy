"""Content for findyourproperty.ae (see tools/findyourproperty.py).

Rules baked in (Mark, project rules):
  * villas and townhouses only, no apartments
  * a listing shows its price ONLY when it has a DLD/Trakheesi advertising permit (permit or permit_qr set)
  * no owner names, phone numbers or unit numbers on the site
  * price guides quote their source and date; they are guides, not valuations
  * no exclusivity claims, no exaggeration, never mention drone footage
"""

# ---------------------------------------------------------------- communities
# guide: list of (label EN, label AR, value) rows. Keep every figure sourced in `src`.
COMMUNITIES = [
  dict(slug="palm-jebel-ali", name="Palm Jebel Ali", ar="نخلة جبل علي", dev="Nakheel", area="Jebel Ali", area_ar="جبل علي",
       types="5–7 bed beach and frond villas", types_ar="فلل شاطئية وفلل على السعف من 5 إلى 7 غرف",
       img="pja-beach-villas-evening.webp",
       blurb="The new Palm. Frond villas and Beach Collection homes with private beach, sold off-plan by Nakheel and now trading on resale from original buyers.",
       blurb_ar="النخلة الجديدة. فلل على السعف ومنازل مجموعة الشاطئ مع شاطئ خاص، بيعت على المخطط من نخيل وتُتداول الآن كإعادة بيع من المشترين الأوائل.",
       guide=[("Asking range, all villas", "نطاق الأسعار المطلوبة لكل الفلل", "AED 17M – 54M"),
              ("Median asking price", "متوسط السعر المطلوب", "AED 23M"),
              ("Asking price per sq ft", "السعر المطلوب للقدم المربع", "median about AED 2,740")],
       src="Bayut villa listings (44 live), 5 Dec 2026. Asking prices, not sold prices.",
       src_ar="إعلانات الفلل على بيوت (44 إعلاناً)، 5 ديسمبر 2026. أسعار مطلوبة وليست أسعار بيع فعلية.",
       faq=[("Can I buy a Palm Jebel Ali villa on resale before handover?", "Yes. Original buyers can sell before handover once the developer's resale conditions are met (usually a set share of the price paid). The buyer takes over the remaining payment plan."),
            ("What is the cheapest villa on Palm Jebel Ali?", "On 5 Dec 2026 asking prices started around AED 17M for a five or six bedroom Beach Collection villa. Ask for today's lowest permitted listings.")],
       faq_ar=[("هل يمكن شراء فيلا في نخلة جبل علي كإعادة بيع قبل التسليم؟", "نعم. يمكن للمشتري الأصلي البيع قبل التسليم عند استيفاء شروط المطور لإعادة البيع (عادة نسبة محددة من السعر مدفوعة). ويتولى المشتري الجديد باقي خطة الدفع."),
               ("ما أرخص فيلا في نخلة جبل علي؟", "في 5 ديسمبر 2026 بدأت الأسعار المطلوبة من حوالي 17 مليون درهم لفيلا من خمس أو ست غرف في مجموعة الشاطئ. اطلب أرخص الإعلانات المرخصة اليوم.")]),
  dict(slug="palm-jumeirah", name="Palm Jumeirah", ar="نخلة جميرا", dev="Nakheel", area="Palm Jumeirah", area_ar="نخلة جميرا",
       types="Garden Homes, Signature Villas, frond villas", types_ar="منازل الحدائق، فلل سيغنتشر، فلل السعف",
       blurb="Dubai's established island address. Villas on the fronds with private beach, from original Garden Homes to rebuilt Signature Villas.",
       blurb_ar="العنوان الأشهر في دبي. فلل على السعف مع شاطئ خاص، من منازل الحدائق الأصلية إلى فلل سيغنتشر المعاد بناؤها."),
  dict(slug="jebel-ali-village", name="Jebel Ali Village", ar="قرية جبل علي", dev="Nakheel", area="Al Furjan / Jebel Ali", area_ar="الفرجان / جبل علي",
       types="4–5 bed villas", types_ar="فلل من 4 إلى 5 غرف",
       blurb="Nakheel's redeveloped village of family villas, minutes from Al Maktoum Road, the Metro and Ibn Battuta.",
       blurb_ar="قرية نخيل المعاد تطويرها بفلل عائلية، على بعد دقائق من شارع آل مكتوم والمترو وابن بطوطة."),
  dict(slug="jumeirah-park", name="Jumeirah Park", ar="جميرا بارك", dev="Nakheel", area="Jumeirah Lakes / Al Sufouh", area_ar="أبراج بحيرات جميرا / الصفوح",
       types="3–6 bed villas on large plots", types_ar="فلل من 3 إلى 6 غرف على قطع كبيرة",
       blurb="Large-plot family villas in gated districts, with Legacy, Regional and Heritage styles and plenty of renovated homes.",
       blurb_ar="فلل عائلية على قطع كبيرة في أحياء مسوّرة، بطرازات ليغاسي وريجونال وهيريتج، والعديد منها مجدد.",
       guide=[("5-bed villas, asking", "فلل 5 غرف، السعر المطلوب", "AED 14.2M – 22M"),
              ("Typical 5-bed built-up area", "المساحة المبنية النموذجية لفيلا 5 غرف", "about 5,400 sq ft")],
       src="Live portal listings for upgraded 5-bed villas, 21 Nov 2026.",
       src_ar="إعلانات البوابات لفلل 5 غرف مجددة، 21 نوفمبر 2026."),
  dict(slug="jumeirah-islands", name="Jumeirah Islands", ar="جزر جميرا", dev="Nakheel", area="Jumeirah Lakes", area_ar="بحيرات جميرا",
       types="4–6 bed villas around lakes", types_ar="فلل من 4 إلى 6 غرف حول البحيرات",
       blurb="Villas grouped on themed islands around lakes, close to JLT and Dubai Marina. Many lake-view and rebuilt homes.",
       blurb_ar="فلل موزعة على جزر حول البحيرات، قريبة من أبراج بحيرات جميرا ودبي مارينا. كثير منها بإطلالة على البحيرة أو معاد بناؤه."),
  dict(slug="nad-al-sheba-gardens", name="Nad Al Sheba Gardens", ar="حدائق ند الشبا", dev="Meraas", area="Nad Al Sheba", area_ar="ند الشبا",
       img="nad-al-sheba-gardens-pool-render.webp",
       types="3–7 bed townhouses and villas", types_ar="تاون هاوس وفلل من 3 إلى 7 غرف",
       blurb="Meraas villas and townhouses near Meydan and Downtown, sold in phases, with parks and a central lagoon.",
       blurb_ar="فلل وتاون هاوس من مِراس قرب ميدان ووسط المدينة، تُطرح على مراحل، مع حدائق وبحيرة مركزية.",
       guide=[("3-bed, sold", "3 غرف، مباع", "AED 5.2M – 6.6M (Sep–Nov 2026)"),
              ("Phase 4 4-bed, asking", "المرحلة 4، 4 غرف، مطلوب", "AED 9.7M – 13M (Nov 2026)"),
              ("5-bed, sold", "5 غرف، مباع", "AED 14.85M (Aug 2026)")],
       src="DLD transfers and live portal listings, Aug–Nov 2026.",
       src_ar="معاملات دائرة الأراضي والأملاك والإعلانات الحالية، أغسطس إلى نوفمبر 2026."),
  dict(slug="opal-gardens", name="Opal Gardens", ar="أوبال جاردنز", dev="Meydan", area="District 11, MBR City", area_ar="الحي 11، مدينة محمد بن راشد",
       types="4-bed townhouses, 4–6 bed villas", types_ar="تاون هاوس 4 غرف وفلل من 4 إلى 6 غرف",
       blurb="A gated Meydan community of 435 homes around a crystal lagoon, with a 5 km trail, in MBR City District 11.",
       blurb_ar="مجتمع مسوّر من ميدان يضم 435 منزلاً حول بحيرة كريستالية، مع مسار بطول 5 كم، في الحي 11 بمدينة محمد بن راشد.",
       guide=[("Average sold price per sq ft", "متوسط سعر البيع للقدم المربع", "about AED 1,550"),
              ("4-bed, about 5,150 sq ft", "4 غرف، حوالي 5,150 قدم", "AED 9.2M – 9.5M"),
              ("4-bed, about 4,900 sq ft", "4 غرف، حوالي 4,900 قدم", "AED 6.5M – 6.95M"),
              ("3,560 – 3,810 sq ft homes", "منازل 3,560 إلى 3,810 قدم", "AED 5.0M – 7.0M")],
       src="DLD transfers, 10–25 Nov 2026.",
       src_ar="معاملات دائرة الأراضي والأملاك، 10 إلى 25 نوفمبر 2026."),
  dict(slug="district-one", name="District One", ar="ديستركت ون", dev="Meydan Sobha", area="MBR City", area_ar="مدينة محمد بن راشد",
       types="4–7 bed villas", types_ar="فلل من 4 إلى 7 غرف",
       blurb="Contemporary villas around a crystal lagoon and long green belt, minutes from Downtown Dubai.",
       blurb_ar="فلل عصرية حول بحيرة كريستالية وحزام أخضر طويل، على بعد دقائق من وسط دبي."),
  dict(slug="athlon", name="Athlon", ar="أثلون", dev="Aldar", area="Dubailand", area_ar="دبي لاند",
       types="3–4 bed townhouses, 3–6 bed villas", types_ar="تاون هاوس 3 و4 غرف وفلل من 3 إلى 6 غرف",
       img="athlon-townhouses.webp",
       blurb="Aldar's active-living community: running and cycling loops, padel, pools and a Signature Clubhouse, next to Al Qudra.",
       blurb_ar="مجتمع الدار للحياة النشطة: مسارات للجري والدراجات وبادل ومسابح ونادٍ رئيسي، بجوار القدرة.",
       guide=[("3-bed townhouse, asking", "تاون هاوس 3 غرف، مطلوب", "from about AED 2.7M"),
              ("4-bed townhouse, asking", "تاون هاوس 4 غرف، مطلوب", "AED 3.9M – 4.4M")],
       src="Live portal listings, 25 Nov 2026.",
       src_ar="الإعلانات الحالية، 25 نوفمبر 2026."),
  dict(slug="damac-lagoons", name="DAMAC Lagoons", ar="داماك لاجونز", dev="DAMAC", area="Dubailand", area_ar="دبي لاند",
       types="4–7 bed townhouses and villas", types_ar="تاون هاوس وفلل من 4 إلى 7 غرف",
       blurb="Mediterranean-themed clusters such as Portofino, Santorini and Costa Brava, set around lagoons.",
       blurb_ar="مجموعات بطابع متوسطي مثل بورتوفينو وسانتوريني وكوستا برافا، حول بحيرات."),
  dict(slug="dubai-hills-estate", name="Dubai Hills Estate", ar="دبي هيلز استيت", dev="Emaar", area="MBR City", area_ar="مدينة محمد بن راشد",
       types="3–7 bed townhouses and villas", types_ar="تاون هاوس وفلل من 3 إلى 7 غرف",
       blurb="Golf course, park and mall at the centre of Dubai. Townhouses in Maple and villas in Sidra, Fairway and the golf-front clusters.",
       blurb_ar="ملعب غولف وحديقة ومول في قلب دبي. تاون هاوس في مابل وفلل في سدرة وفيرواي والمجموعات المطلة على الغولف."),
  dict(slug="the-acres", name="The Acres", ar="ذا آكرز", dev="Meraas", area="Dubailand", area_ar="دبي لاند",
       img="the-acres-estates-villa-dusk-render.webp",
       types="3–6 bed villas", types_ar="فلل من 3 إلى 6 غرف",
       blurb="Meraas villas on generous plots with lagoons and trails, a newer address for families in Dubailand.",
       blurb_ar="فلل من مِراس على قطع واسعة مع بحيرات ومسارات، عنوان جديد للعائلات في دبي لاند."),
]

# ---------------------------------------------------------------- listings
# Mark confirms each one before go-live. price shows ONLY with permit / permit_qr.
LISTINGS = [
  dict(id="FYP-1001", community="palm-jebel-ali", type="Villa", beds=5, baths=6, bua=8465, plot=7563,
       status="Off-plan resale", status_ar="إعادة بيع على المخطط",
       title="Beach villa on Frond E", title_ar="فيلا شاطئية على السعفة E",
       price=19699000, permit="", permit_qr="pja-frond-e-crystal-springs-permit-qr.png",
       note="Priced AED 1.2M below its original price.", note_ar="بسعر أقل بـ 1.2 مليون درهم من السعر الأصلي.",
       photos=["pja-frond-e-crystal-springs-exterior-evening.webp", "pja-frond-e-crystal-springs-living.webp",
               "pja-frond-e-crystal-springs-family-room.webp", "pja-frond-e-crystal-springs-bedroom.webp",
               "pja-frond-e-crystal-springs-bathroom.webp", "pja-crystal-springs-floor-plan.webp"]),
  dict(id="FYP-1002", community="athlon", type="Townhouse", beds=3, baths=4, bua=None, plot=None,
       status="Off-plan resale", status_ar="إعادة بيع على المخطط",
       title="3-bed townhouse", title_ar="تاون هاوس 3 غرف",
       price=3100000, permit="", permit_qr="", note="Below original price.", note_ar="أقل من السعر الأصلي.",
       photos=["athlon-townhouses.webp", "athlon-interior.webp", "athlon-loop.webp"]),
  dict(id="FYP-1003", community="jebel-ali-village", type="Villa", beds=5, baths=6, bua=None, plot=None,
       status="Resale", status_ar="إعادة بيع",
       title="5-bed villa", title_ar="فيلا 5 غرف",
       price=11000000, permit="", permit_qr="", note="", note_ar="", photos=[]),
  dict(id="FYP-1004", community="opal-gardens", type="Villa", beds=4, baths=5, bua=5147, plot=6532,
       status="Resale", status_ar="إعادة بيع",
       title="4-bed corner villa", title_ar="فيلا زاوية 4 غرف",
       price=10200000, permit="", permit_qr="", note="Standalone corner plot.", note_ar="فيلا مستقلة على قطعة زاوية.", photos=[]),
]

# ---------------------------------------------------------------- per-sq-ft benchmarks (for "where this listing stands")
# community slug -> (low, median, high, label, source). Only sourced figures.
PSF = {
  "palm-jebel-ali": (2327, 2922, 3564, "asking price per sq ft, all villas", "live portal listings, 22 Nov 2026"),
}

# ---------------------------------------------------------------- new projects (developer launches; villas/townhouses only)
# Prices withheld on the site until an advertising permit is in hand (same rule as listings).
PROJECTS = [
  dict(slug="palm-jebel-ali-frond-j-beach-collection", name="Frond J Beach Collection", ar="مجموعة الشاطئ على السعفة J",
       community="palm-jebel-ali", dev="Nakheel", units="20 villas", units_ar="20 فيلا", beds="5 and 6 bedrooms", beds_ar="5 و6 غرف",
       size="Built-up about 7,723 sq ft, plots 7,373 – 8,553 sq ft", size_ar="مساحة مبنية حوالي 7,723 قدم، وقطع من 7,373 إلى 8,553 قدم",
       plan="20% down payment, then instalments to 30% by March 2030", plan_ar="دفعة أولى 20%، ثم أقساط حتى 30% بحلول مارس 2030",
       status="Developer release, Dec 2026", status_ar="طرح من المطور، ديسمبر 2026", img="palm-jebel-ali-beach-villas.webp",
       insight="Resale beach villas on Palm Jebel Ali are currently asking less than this developer release, so compare both before you buy.",
       insight_ar="فلل الشاطئ المعروضة لإعادة البيع في نخلة جبل علي تُطلب حالياً بأسعار أقل من هذا الطرح، لذا قارن بين الخيارين قبل الشراء.",
       src="Developer sales announcements, 2 Dec 2026."),
  dict(slug="athlon-new-phases", name="Athlon new phases", ar="المراحل الجديدة في أثلون",
       community="athlon", dev="Aldar", units="Townhouses and villas", units_ar="تاون هاوس وفلل", beds="3 to 6 bedrooms", beds_ar="من 3 إلى 6 غرف",
       size="Townhouses and standard and premium villas", size_ar="تاون هاوس وفلل عادية ومميزة",
       plan="Launch payment plans from 5% down", plan_ar="خطط دفع عند الإطلاق تبدأ بدفعة 5%",
       status="Developer release, Nov 2026", status_ar="طرح من المطور، نوفمبر 2026", img="athlon-premium-villa.webp",
       insight="Resale townhouses in earlier Athlon phases compete directly with the new releases, often with more paid and earlier handover.",
       insight_ar="التاون هاوس المعروضة لإعادة البيع في المراحل السابقة تنافس الطرح الجديد مباشرة، وغالباً بنسبة مدفوعة أعلى وتسليم أقرب.",
       src="Portal and developer listings, 25 Nov 2026."),
]

# ---------------------------------------------------------------- official developer renders (community gallery)
# From the developers' public broker toolkits (cloud.info.dhre.ae, Dec 2026). Renders, not photos of a listed home.
GALLERY = {
  "palm-jebel-ali": [("palm-jebel-ali-beach-villa-render.webp", "Beach villa render"), ("palm-jebel-ali-frond-villas-render.webp", "Frond villas render"),
                     ("palm-jebel-ali-aerial-render.webp", "Palm Jebel Ali aerial render"), ("palm-jebel-ali-beach-render.webp", "Beach render"),
                     ("palm-jebel-ali-beach-sunset-render.webp", "Sunset render")],
  "nad-al-sheba-gardens": [("nad-al-sheba-gardens-pool-render.webp", "Community pool render"), ("nad-al-sheba-gardens-villa-render.webp", "Villa render"),
                           ("nad-al-sheba-gardens-street-render.webp", "Townhouse street render"), ("nad-al-sheba-gardens-park-render.webp", "Park and sports render"), ("nad-al-sheba-gardens-living-render.webp", "Living room render")],
  "the-acres": [("the-acres-estates-villa-dusk-render.webp", "The Acres Estates villa render"), ("the-acres-estates-villa-pool-render.webp", "Villa and pool render"),
                ("the-acres-lagoon-render.webp", "Lagoon render"),
                ("the-acres-beach-render.webp", "Lagoon beach render"), ("the-acres-aerial-render.webp", "Community aerial render")],
}

# ---------------------------------------------------------------- brochures (download after name + WhatsApp)
# (file in brochures/, title EN, title AR, pages). Developer material, web-compressed. No price lists (permit rule).
BROCHURES = {
  "palm-jebel-ali": [("palm-jebel-ali-brochure.pdf", "Palm Jebel Ali brochure (Nakheel)", "كتيب نخلة جبل علي (نخيل)", 42),
                     ("palm-jebel-ali-villa-collection-brochure.pdf", "Villa Collection brochure, Beach and Coral villas", "كتيب مجموعة الفلل، فلل الشاطئ والمرجان", 113),
                     ("palm-jebel-ali-floor-plans.pdf", "Villa floor plans", "مخططات الفلل", 12),
                     ("palm-jebel-ali-master-plan.pdf", "Master plan", "المخطط العام", 6)],
  "nad-al-sheba-gardens": [("nad-al-sheba-gardens-phase-11-brochure.pdf", "Phase 11 brochure (Meraas)", "كتيب المرحلة 11 (مِراس)", 37),
                           ("nad-al-sheba-gardens-phase-11-floor-plans.pdf", "Phase 11 floor plans", "مخططات المرحلة 11", 19),
                           ("nad-al-sheba-gardens-phase-9-brochure.pdf", "Phase 9 brochure", "كتيب المرحلة 9", 54),
                           ("nad-al-sheba-gardens-phase-9-floor-plans.pdf", "Phase 9 floor plans", "مخططات المرحلة 9", 20)],
  "the-acres": [("the-acres-brochure.pdf", "The Acres brochure (Meraas)", "كتيب ذا آكرز (مِراس)", 60),
                ("the-acres-floor-plans.pdf", "The Acres floor plans", "مخططات ذا آكرز", 17),
                ("the-acres-estates-brochure.pdf", "The Acres Estates brochure", "كتيب ذا آكرز استيتس", 104),
                ("the-acres-estates-floor-plans.pdf", "The Acres Estates floor plans", "مخططات ذا آكرز استيتس", 21),
                ("the-acres-master-plans.pdf", "The Acres and The Acres Estates master plans", "المخططات العامة لذا آكرز وذا آكرز استيتس", 2)],
}
