#!/usr/bin/env python3
"""findyourproperty.ae: villa and townhouse portal for Mark Darsy (BRN 52456). Started 2 Dec 2026.

  python3 tools/findyourproperty.py               -> findyourproperty/   (production build, folder URLs)
  python3 tools/findyourproperty.py --preview DIR -> same site with .../index.html links, for review

Static, fast, bilingual (English + Arabic, /ar/). Content lives in tools/fyp_data.py.
LIVE stays False (noindex, robots disallow) until Mark says go and the domain points at the hosting.
Every enquiry form emails Mark (FormSubmit) and opens WhatsApp +971 58 541 4999 with the message pre-written.
"""
import html, json, os, re, shutil, sys
from urllib.parse import quote
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fyp_data import COMMUNITIES, LISTINGS, PSF, PROJECTS, GALLERY, BROCHURES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "findyourproperty")
DOMAIN = "findyourproperty.ae"
LIVE = False
BRN = "52456"
PHONE, TEL, WA = "+971 58 541 4999", "+971585414999", "https://wa.me/971585414999"
FORMSUBMIT = "https://formsubmit.co/ajax/715e5c60acd46c05a631cf518901d219"
GA4_ID = ""  # new GA4 property for this domain; empty = no analytics tag
IMG_SRC = [os.path.join(ROOT, "site", "images"), os.path.join(ROOT, "villa-specialist", "img")]
FONT_SRC = os.path.join(ROOT, "villa-specialist", "fonts")
PREVIEW = False
UPDATED = "2026-12-05"
UPDATED_TXT = {"en": "Updated 5 December 2026", "ar": "آخر تحديث 5 ديسمبر 2026"}
OG_IMG = "img/pja-beach-villas-evening.webp"
BROCHURE_SRC = os.environ.get("FYP_BROCHURES", "/mnt/project-files/findyourproperty/brochures")
CBY = {c["slug"]: c for c in COMMUNITIES}
_STOCK_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fyp_stock.json")
STOCK = json.load(open(_STOCK_F, encoding="utf-8")) if os.path.exists(_STOCK_F) else []
for _l in STOCK:
    if not _l.get("op_date"): _l["op"] = None  # OP without a date = unclear, leave it out
_HO_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fyp_handover.json")
HANDOVER = json.load(open(_HO_F, encoding="utf-8")) if os.path.exists(_HO_F) else {}
_DEV_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fyp_ellington.json")
DEVPROJ = json.load(open(_DEV_F, encoding="utf-8")) if os.path.exists(_DEV_F) else []
for _l in STOCK:
    if _l["id"] in HANDOVER: _l.update(HANDOVER[_l["id"]])
LISTINGS = [l for l in LISTINGS if l["id"] == "FYP-1001"] + STOCK
EXTRA_AREAS = {}
for _l in STOCK:
    if _l["community"].startswith("x-") and _l["community"] not in CBY:
        CBY[_l["community"]] = {"slug": _l["community"], "name": _l["area"], "ar": _l.get("area_ar") or _l["area"], "page": False}
        EXTRA_AREAS[_l["community"]] = CBY[_l["community"]]
PERMIT_ONLY = os.environ.get("FYP_PERMIT_ONLY") == "1"
def is_page(c): return c.get("page", True)

def esc(s): return html.escape(str(s), quote=True)
def aed(n): return "AED " + f"{n:,.0f}"
def has_permit(l): return bool(l.get("permit") or l.get("permit_qr"))
def show_price(l): return has_permit(l) or (not PERMIT_ONLY and l.get("src") == "crm")

# ---------------------------------------------------------------- strings
S = {
 "en": dict(
   brand_tag="Villas & townhouses in Dubai", buy="Buy", communities="Communities", sell="Sell / Value", request="Request a villa",
   tools="Calculators", about="About", lang_other="العربية", wa="WhatsApp",
   hero_h="Find your villa in Dubai.<br><em>Straight from the owner.</em>",
   hero_p="Only villas and townhouses. One home, one listing, no duplicates. Every price confirmed with the owner, and price guides from real sales.",
   any_comm="Any community", any_type="Villa or townhouse", any_beds="Any beds", any_budget="Any budget", search="Search",
   villa="Villa", townhouse="Townhouse", beds_n="{n}+ beds", up_to="Up to {v}",
   trust=["Villas & townhouses only", "Owner-confirmed prices", "Price guides from real sales", "Free valuation for owners"],
   why_h="Why search here, not on the big portals", why=[
     ("One villa, one listing", "Big portals show the same villa ten times from ten agents at ten prices. Here every home appears once, with the real asking price."),
     ("Real numbers", "Each community page shows recent DLD sales and asking ranges with the date and source, so you know what a fair price looks like before you call."),
     ("Can't find it? We ask the owners", "Tell us the community, size and budget. We speak to owners in that community who are not advertising yet, and come back with matches."),
   ],
   featured="Homes for sale now", see_all="See all homes", comm_h="Villa communities we cover", comm_p="Price guides, home types and FAQs for each community.",
   guide="Price guide", ask_guide="Latest DLD sales on WhatsApp", view_comm="View community",
   owner_h="Own a villa or townhouse?", owner_p="Get a free written valuation based on recent DLD sales and live competing listings, and a free premium listing. Sell, rent out, or sell and reinvest.",
   owner_cta="Get my free valuation", req_h="Looking for something specific?", req_p="Tell us what you want. We search listings and speak to owners who have not listed yet.",
   req_cta="Send my request", tools_h="Know your numbers", cost_t="Buying costs calculator", cost_p="DLD fee, trustee, agency and mortgage costs on any price.",
   mort_t="Mortgage calculator", mort_p="Monthly payment, down payment and loan size.",
   faq_h="Questions buyers ask",
   faqs=[("Do you only list villas and townhouses?", "Yes. No apartments. Every listing is a villa or townhouse in a Dubai community."),
         ("Why do some homes show 'price on request'?", "In Dubai a property can be advertised with a price only after the Dubai Land Department issues an advertising permit. Until the permit is issued we share the price privately."),
         ("Where do your price guides come from?", "From Dubai Land Department transfer records and live portal listings, with the date on every figure. They are guides, not valuations."),
         ("What does it cost to buy?", "Usually about 7% on top of the price for a cash buyer: 4% DLD fee, 2% agency fee plus VAT, and registration fees. Use the buying costs calculator for your number.")],
   name="Your name", phone="Phone / WhatsApp", email="Email (optional)", community="Community", type="Home type", beds="Bedrooms",
   budget="Budget", size="Built-up area (sq ft, optional)", plan="Plan", plan_sell="Sell", plan_rent="Rent out", plan_both="Not sure yet",
   timeline="Timeline", t_now="Now", t_3m="Within 3 months", t_later="Later", pay="Cash or mortgage", cash="Cash", mortgage="Mortgage",
   notes="Anything else (optional)", sent="Thank you. WhatsApp is opening with your message. Mark Darsy will reply shortly.",
   results="{n} homes", none="No homes match yet. Send this search as a request and we will ask owners in the community.",
   reset="Clear filters", por="Price on request", permit_pending="Permit pending", permit_ok="DLD permit", bed_s="beds", bath_s="baths", op_h="Original price", ho_h="Handover", ho_est="est.", onho_h="On handover", of_op="of original price", apartment="Apartment", size_s="sq ft total size", other_areas="Other areas", with_agent="Through Mark Darsy, BRN {brn}",
   sqft="sq ft BUA", plot_s="sq ft plot", ask_wa="Ask on WhatsApp", call="Call", ref="Ref", details="Details", photos_req="Photos on request",
   by="Listed by Mark Darsy, BRN {brn}", scan="Scan to verify the advertising permit.",
   similar="More in {c}", in_comm="Homes for sale in {c}", no_in_comm="No public listings in {c} right now. Owners here often sell privately: send a request.",
   at_glance="At a glance", developer="Developer", location="Location", home_types="Home types", source="Source",
   guide_note="Guides, not valuations. Ask for the exact comparable sales for your home.",
   alert_cta="Get new {c} villas on WhatsApp", value_cta="Value my {c} home",
   comp_h="Compare communities", col_comm="Community", col_dev="Developer", col_types="Homes", col_guide="Guide",
   cost_price="Property price (AED)", cost_mort="Buying with a mortgage", cost_down="Down payment %", cost_total="Total cash needed",
   cost_rows=["DLD transfer fee (4%)", "Title deed fee", "Trustee office fee (incl. VAT)", "Agency fee (2% + VAT)", "Mortgage registration (0.25% + AED 290)", "Bank arrangement fee (up to 1% + VAT)", "Valuation fee (approx.)"],
   mort_rate="Interest rate % (example)", mort_years="Term (years)", mort_monthly="Monthly payment", mort_loan="Loan amount",
   mort_note="Example only. Banks usually lend up to 80% for a first home under AED 5M for UAE residents, 70% above AED 5M, and less for non-residents. Confirm with your bank.",
   cost_note="Typical Dubai fees for a ready resale villa. Off-plan resales also pay the developer's transfer fee. Confirm the final figures before you sign.",
   about_h="Mark Darsy, villa specialist", about_p=["FindYourProperty.ae is run by Mark Darsy, a RERA-registered broker (BRN 52456) who works only on villas and townhouses in Dubai communities, led by Palm Jebel Ali, Palm Jumeirah and Nad Al Sheba Gardens.",
     "Buyers get honest advice on position and value, the exact comparable sales, and access to owners who are not advertising. Owners get a free valuation and a free premium listing.",
     "Services: free valuation, free premium listing, resale and leasing, furnishing and maintenance."],
   privacy="Privacy", rights="Mark Darsy · RERA BRN {brn}", foot_p="Villas and townhouses for sale in Dubai, direct from owners. Every price confirmed with the owner.",
   sell_h="Free valuation and free listing", sell_p="Tell us about your home. You get a written price opinion based on recent DLD sales and live competing listings, usually within 24 hours, and a free premium listing if you decide to sell.",
   sell_steps=[("1", "Send your details", "Community, type, size. No unit number needed yet."), ("2", "Get the comparable sales", "Recent DLD transfers and the live competition, side by side."), ("3", "Decide", "Sell, rent out, or hold. No cost and no obligation.")],
   req_full_h="Request a villa", req_full_p="Describe the home you want. We check every listing and speak directly to owners in that community, including ones who have not listed.",
   lead_value="Valuation request", lead_req="Villa request", lead_listing="Listing enquiry", lead_alert="Listing alert",
   home_title="FindYourProperty.ae | Villas & Townhouses for Sale in Dubai, Direct from Owners",
   home_desc="Villas and townhouses for sale in Dubai: Palm Jebel Ali, Palm Jumeirah, Jumeirah Park, Nad Al Sheba Gardens and more. Real DLD price guides, owner-confirmed prices, free valuation.",
   buy_title="Villas & Townhouses for Sale in Dubai | FindYourProperty.ae", buy_desc="Search villas and townhouses for sale in Dubai by community, bedrooms and budget. One listing per home, owner-confirmed prices.",
   comm_title="Dubai Villa Communities: Price Guides & Homes for Sale | FindYourProperty.ae", comm_desc="Compare Dubai villa communities: Palm Jebel Ali, Palm Jumeirah, Jebel Ali Village, Jumeirah Park, Nad Al Sheba Gardens, Opal Gardens and more. Price guides from DLD sales.",
   c_title="{c} Villas for Sale: Prices & Price Guide | FindYourProperty.ae", c_desc="{c} villas and townhouses for sale. {types}. Price guide from recent sales, homes for sale and free valuation.",
   sell_title="Free Villa Valuation in Dubai | Sell or Rent Your Villa | FindYourProperty.ae", sell_desc="Free written valuation for your Dubai villa or townhouse from recent DLD sales, plus a free premium listing. Mark Darsy, BRN 52456.",
   req_title="Request a Villa in Dubai | Off-Market Owners | FindYourProperty.ae", req_desc="Tell us the villa you want. We search listings and speak to owners in the community, including homes not yet on the market.",
   cost_title="Dubai Property Buying Costs Calculator (DLD Fee 4%) | FindYourProperty.ae", cost_desc="Calculate the full cost of buying a villa in Dubai: 4% DLD fee, trustee and title deed fees, agency fee and mortgage costs.",
   mort_title="Dubai Mortgage Calculator for Villas | FindYourProperty.ae", mort_desc="Monthly mortgage payment, down payment and loan amount for a villa in Dubai.",
   about_title="About Mark Darsy, Villa Specialist (BRN 52456) | FindYourProperty.ae", about_desc="Mark Darsy is a RERA-registered broker (BRN 52456) focused on villas and townhouses in Dubai communities.",
   home="Home",
 ),
 "ar": dict(
   brand_tag="فلل وتاون هاوس في دبي", buy="شراء", communities="المجتمعات", sell="بيع / تقييم", request="اطلب فيلا",
   tools="الحاسبات", about="من نحن", lang_other="English", wa="واتساب",
   hero_h="اعثر على فيلتك في دبي.<br><em>مباشرة من المالك.</em>",
   hero_p="فلل وتاون هاوس فقط. منزل واحد وإعلان واحد بلا تكرار. كل سعر مؤكد مع المالك، ودلائل الأسعار من صفقات بيع حقيقية.",
   any_comm="كل المجتمعات", any_type="فيلا أو تاون هاوس", any_beds="أي عدد غرف", any_budget="أي ميزانية", search="بحث",
   villa="فيلا", townhouse="تاون هاوس", beds_n="{n}+ غرف", up_to="حتى {v}",
   trust=["فلل وتاون هاوس فقط", "أسعار مؤكدة مع الملاك", "دلائل أسعار من صفقات حقيقية", "تقييم مجاني للملاك"],
   why_h="لماذا تبحث هنا وليس في البوابات الكبيرة", why=[
     ("فيلا واحدة، إعلان واحد", "البوابات الكبيرة تعرض نفس الفيلا عشر مرات من عشرة وسطاء بعشرة أسعار. هنا يظهر كل منزل مرة واحدة بالسعر الحقيقي."),
     ("أرقام حقيقية", "كل صفحة مجتمع تعرض آخر صفقات الدائرة ونطاقات الأسعار مع التاريخ والمصدر، لتعرف السعر العادل قبل أن تتصل."),
     ("لم تجدها؟ نسأل الملاك", "أخبرنا بالمجتمع والمساحة والميزانية. نتحدث مع ملاك في المجتمع لم يعلنوا بعد، ونعود إليك بالخيارات."),
   ],
   featured="منازل معروضة للبيع الآن", see_all="كل المنازل", comm_h="مجتمعات الفلل التي نغطيها", comm_p="دليل الأسعار وأنواع المنازل والأسئلة الشائعة لكل مجتمع.",
   guide="دليل الأسعار", ask_guide="آخر صفقات الدائرة عبر واتساب", view_comm="عرض المجتمع",
   owner_h="تملك فيلا أو تاون هاوس؟", owner_p="احصل على تقييم مكتوب مجاني مبني على آخر صفقات الدائرة والإعلانات المنافسة، وإعلان مميز مجاني. بيع أو تأجير أو بيع وإعادة استثمار.",
   owner_cta="أريد تقييمي المجاني", req_h="تبحث عن شيء محدد؟", req_p="أخبرنا بما تريد. نبحث في الإعلانات ونتحدث مع ملاك لم يعرضوا منازلهم بعد.",
   req_cta="أرسل طلبي", tools_h="اعرف أرقامك", cost_t="حاسبة تكاليف الشراء", cost_p="رسوم الدائرة والأمين والوساطة والتمويل لأي سعر.",
   mort_t="حاسبة التمويل العقاري", mort_p="القسط الشهري والدفعة الأولى ومبلغ القرض.",
   faq_h="أسئلة يطرحها المشترون",
   faqs=[("هل تعرضون فقط الفلل والتاون هاوس؟", "نعم. لا شقق. كل إعلان فيلا أو تاون هاوس في مجتمع بدبي."),
         ("لماذا تظهر بعض المنازل بعبارة 'السعر عند الطلب'؟", "في دبي لا يجوز الإعلان عن سعر عقار إلا بعد صدور تصريح إعلان من دائرة الأراضي والأملاك. حتى صدور التصريح نشارك السعر بشكل خاص."),
         ("من أين تأتي دلائل الأسعار؟", "من سجلات نقل الملكية في دائرة الأراضي والأملاك والإعلانات الحالية، مع تاريخ كل رقم. هي دلائل وليست تقييمات."),
         ("كم تكلفة الشراء؟", "عادة حوالي 7% فوق السعر للمشتري النقدي: 4% رسوم الدائرة، و2% عمولة الوساطة مع الضريبة، ورسوم التسجيل. استخدم حاسبة تكاليف الشراء.")],
   name="الاسم", phone="الهاتف / واتساب", email="البريد الإلكتروني (اختياري)", community="المجتمع", type="نوع المنزل", beds="غرف النوم",
   budget="الميزانية", size="المساحة المبنية (قدم مربع، اختياري)", plan="الخطة", plan_sell="بيع", plan_rent="تأجير", plan_both="لم أقرر بعد",
   timeline="التوقيت", t_now="الآن", t_3m="خلال 3 أشهر", t_later="لاحقاً", pay="نقداً أو تمويل", cash="نقداً", mortgage="تمويل عقاري",
   notes="ملاحظات أخرى (اختياري)", sent="شكراً لك. يفتح واتساب الآن برسالتك. سيرد مارك دارسي قريباً.",
   results="{n} منازل", none="لا توجد منازل مطابقة بعد. أرسل هذا البحث كطلب وسنسأل الملاك في المجتمع.",
   reset="مسح الفلاتر", por="السعر عند الطلب", permit_pending="التصريح قيد الإصدار", permit_ok="تصريح الدائرة", bed_s="غرف", bath_s="حمامات", op_h="السعر الأصلي", ho_h="التسليم", ho_est="تقديري", onho_h="عند التسليم", of_op="من السعر الأصلي", apartment="شقة", size_s="قدم مربع المساحة الكاملة", other_areas="مناطق أخرى", with_agent="عبر مارك دارسي، رقم الوسيط {brn}",
   sqft="قدم² مبني", plot_s="قدم² أرض", ask_wa="اسأل عبر واتساب", call="اتصال", ref="المرجع", details="التفاصيل", photos_req="الصور عند الطلب",
   by="معروض من مارك دارسي، رقم الوسيط {brn}", scan="امسح الرمز للتحقق من تصريح الإعلان.",
   similar="المزيد في {c}", in_comm="منازل للبيع في {c}", no_in_comm="لا توجد إعلانات عامة في {c} الآن. كثير من الملاك هنا يبيعون بشكل خاص: أرسل طلباً.",
   at_glance="نظرة سريعة", developer="المطور", location="الموقع", home_types="أنواع المنازل", source="المصدر",
   guide_note="دلائل وليست تقييمات. اطلب صفقات البيع المماثلة لمنزلك.",
   alert_cta="استلم فلل {c} الجديدة عبر واتساب", value_cta="قيّم منزلي في {c}",
   comp_h="قارن المجتمعات", col_comm="المجتمع", col_dev="المطور", col_types="المنازل", col_guide="الدليل",
   cost_price="سعر العقار (درهم)", cost_mort="الشراء بتمويل عقاري", cost_down="الدفعة الأولى %", cost_total="إجمالي النقد المطلوب",
   cost_rows=["رسوم نقل الملكية (4%)", "رسوم سند الملكية", "رسوم مكتب الأمين (مع الضريبة)", "عمولة الوساطة (2% + ضريبة)", "تسجيل الرهن (0.25% + 290 درهم)", "رسوم البنك (حتى 1% + ضريبة)", "رسوم التقييم (تقريبية)"],
   mort_rate="نسبة الفائدة % (مثال)", mort_years="المدة (سنوات)", mort_monthly="القسط الشهري", mort_loan="مبلغ القرض",
   mort_note="مثال فقط. تمول البنوك عادة حتى 80% لأول منزل أقل من 5 ملايين درهم للمقيمين، و70% فوق 5 ملايين، ونسبة أقل لغير المقيمين. تأكد من بنكك.",
   cost_note="رسوم دبي المعتادة لفيلا جاهزة معاد بيعها. إعادة البيع على المخطط تشمل أيضاً رسوم نقل المطور. تأكد من الأرقام النهائية قبل التوقيع.",
   about_h="مارك دارسي، متخصص الفلل", about_p=["يدير موقع FindYourProperty.ae مارك دارسي، وسيط مسجل لدى ريرا (رقم الوسيط 52456) يعمل فقط على الفلل والتاون هاوس في مجتمعات دبي، وعلى رأسها نخلة جبل علي ونخلة جميرا وحدائق ند الشبا.",
     "يحصل المشترون على نصيحة صادقة حول الموقع والقيمة، وصفقات البيع المماثلة، والوصول إلى ملاك لا يعلنون. ويحصل الملاك على تقييم مجاني وإعلان مميز مجاني.",
     "الخدمات: تقييم مجاني، إعلان مميز مجاني، إعادة البيع والتأجير، التأثيث والصيانة."],
   privacy="الخصوصية", rights="مارك دارسي · رقم الوسيط {brn}", foot_p="فلل وتاون هاوس للبيع في دبي مباشرة من الملاك. كل سعر مؤكد مع المالك.",
   sell_h="تقييم مجاني وإعلان مجاني", sell_p="أخبرنا عن منزلك. تحصل على رأي سعري مكتوب مبني على آخر صفقات الدائرة والإعلانات المنافسة، عادة خلال 24 ساعة، وإعلان مميز مجاني إذا قررت البيع.",
   sell_steps=[("1", "أرسل بياناتك", "المجتمع والنوع والمساحة. لا حاجة لرقم الوحدة الآن."), ("2", "استلم الصفقات المماثلة", "آخر صفقات الدائرة والمنافسة الحالية جنباً إلى جنب."), ("3", "قرّر", "بيع أو تأجير أو احتفاظ. بلا تكلفة وبلا التزام.")],
   req_full_h="اطلب فيلا", req_full_p="صف المنزل الذي تريده. نراجع كل الإعلانات ونتحدث مباشرة مع الملاك في المجتمع، بما فيهم من لم يعلنوا.",
   lead_value="طلب تقييم", lead_req="طلب فيلا", lead_listing="استفسار عن إعلان", lead_alert="تنبيه إعلانات",
   home_title="FindYourProperty.ae | فلل وتاون هاوس للبيع في دبي مباشرة من الملاك",
   home_desc="فلل وتاون هاوس للبيع في دبي: نخلة جبل علي، نخلة جميرا، جميرا بارك، حدائق ند الشبا وغيرها. دلائل أسعار من صفقات الدائرة وتقييم مجاني.",
   buy_title="فلل وتاون هاوس للبيع في دبي | FindYourProperty.ae", buy_desc="ابحث عن فلل وتاون هاوس للبيع في دبي حسب المجتمع وعدد الغرف والميزانية. إعلان واحد لكل منزل.",
   comm_title="مجتمعات الفلل في دبي: دلائل الأسعار والمنازل للبيع | FindYourProperty.ae", comm_desc="قارن مجتمعات الفلل في دبي مع دلائل أسعار من صفقات دائرة الأراضي والأملاك.",
   c_title="فلل للبيع في {c}: الأسعار ودليل الأسعار | FindYourProperty.ae", c_desc="فلل وتاون هاوس للبيع في {c}. {types}. دليل أسعار من آخر الصفقات وتقييم مجاني.",
   sell_title="تقييم فيلا مجاني في دبي | بيع أو تأجير فيلتك | FindYourProperty.ae", sell_desc="تقييم مكتوب مجاني لفيلتك في دبي من آخر صفقات الدائرة، مع إعلان مميز مجاني. مارك دارسي، رقم الوسيط 52456.",
   req_title="اطلب فيلا في دبي | ملاك خارج السوق | FindYourProperty.ae", req_desc="أخبرنا بالفيلا التي تريدها. نبحث في الإعلانات ونتحدث مع الملاك.",
   cost_title="حاسبة تكاليف شراء العقار في دبي (رسوم الدائرة 4%) | FindYourProperty.ae", cost_desc="احسب التكلفة الكاملة لشراء فيلا في دبي: رسوم الدائرة 4% والأمين والوساطة والتمويل.",
   mort_title="حاسبة التمويل العقاري للفلل في دبي | FindYourProperty.ae", mort_desc="القسط الشهري والدفعة الأولى ومبلغ القرض لفيلا في دبي.",
   about_title="عن مارك دارسي، متخصص الفلل (52456) | FindYourProperty.ae", about_desc="مارك دارسي وسيط مسجل لدى ريرا (52456) متخصص في الفلل والتاون هاوس في دبي.",
   home="الرئيسية",
 ),
}

S["en"].update(
  projects="New projects", prices="Villa prices", proj_h="New villa and townhouse projects in Dubai",
  proj_p="Developer launches in the communities we cover, with the payment plan and an honest view of how each compares with resale homes in the same community.",
  plan_l="Payment plan", size_l="Sizes", status_l="Status", units_l="Homes", insight_l="Market view", proj_cta="Get the brochure and payment plan",
  proj_price="Launch price on request (shared privately until an advertising permit is issued).",
  pos_h="Where this price stands", pos_txt="{psf} per sq ft. The {c} {label} runs from {lo} to {hi}, median {med} ({src}).",
  pos_below="{p}% below the community median", pos_above="{p}% above the community median", pos_at="In line with the community median",
  market_h="Dubai villa prices, December 2026", market_p="Price guides for every villa community we cover, in one place, from Dubai Land Department transfers and live listings. Each figure carries its date and source.",
  market_title="Dubai Villa Prices December 2026: Price Guide by Community | FindYourProperty.ae",
  market_desc="Dubai villa and townhouse prices by community, December 2026: Palm Jebel Ali, Jumeirah Park, Nad Al Sheba Gardens, Opal Gardens, Athlon. From DLD sales and live listings.",
  proj_title="New Villa Projects in Dubai: Launches & Payment Plans | FindYourProperty.ae",
  proj_desc="New villa and townhouse launches in Dubai: Palm Jebel Ali Frond J Beach Collection, Athlon new phases. Payment plans, sizes and how they compare with resale.",
  guide_t="Buying a villa in Dubai: the complete guide",
  key_facts="Key facts",
)
S["ar"].update(
  projects="مشاريع جديدة", prices="أسعار الفلل", proj_h="مشاريع فلل وتاون هاوس جديدة في دبي",
  proj_p="إطلاقات المطورين في المجتمعات التي نغطيها، مع خطة الدفع ورأي صادق في مقارنتها مع منازل إعادة البيع في نفس المجتمع.",
  plan_l="خطة الدفع", size_l="المساحات", status_l="الحالة", units_l="المنازل", insight_l="رأينا في السوق", proj_cta="احصل على البروشور وخطة الدفع",
  proj_price="سعر الإطلاق عند الطلب (يُشارك بشكل خاص حتى صدور تصريح الإعلان).",
  pos_h="موقع هذا السعر في السوق", pos_txt="{psf} للقدم المربع. نطاق {label} في {c} من {lo} إلى {hi}، والوسيط {med} ({src}).",
  pos_below="أقل من وسيط المجتمع بنسبة {p}%", pos_above="أعلى من وسيط المجتمع بنسبة {p}%", pos_at="مطابق لوسيط المجتمع",
  market_h="أسعار الفلل في دبي، ديسمبر 2026", market_p="دلائل الأسعار لكل مجتمعات الفلل التي نغطيها في مكان واحد، من معاملات دائرة الأراضي والأملاك والإعلانات الحالية، مع تاريخ ومصدر كل رقم.",
  market_title="أسعار الفلل في دبي ديسمبر 2026: دليل الأسعار حسب المجتمع | FindYourProperty.ae",
  market_desc="أسعار الفلل والتاون هاوس في دبي حسب المجتمع، ديسمبر 2026، من صفقات الدائرة والإعلانات الحالية.",
  proj_title="مشاريع فلل جديدة في دبي: الإطلاقات وخطط الدفع | FindYourProperty.ae",
  proj_desc="إطلاقات فلل وتاون هاوس جديدة في دبي مع خطط الدفع والمساحات ومقارنتها بإعادة البيع.",
  guide_t="دليل شراء فيلا في دبي",
  key_facts="حقائق رئيسية",
)

AGENT_IMG = "mark-darsy-authentic-advisor-v2.webp"
S["en"].update(
  agent="Your agent", agent_role="Villa Specialist", agent_name="Mark Darsy",
  agent_h="One agent. Every villa.", agent_p="Property portals show you thousands of agents and the same villa listed five times. Here you deal with one villa specialist who knows every home, every owner and every recent sale in the communities he covers.",
  agent_badges=["RERA-registered broker, BRN {brn}", "Villas and townhouses only", "English and Arabic"],
  agent_stats=[("{nc}", "villa communities covered"), ("{nl}", "homes on this site"), ("Daily", "price and new-launch checks"), ("24h", "written valuation")],
  agent_focus_h="Communities I cover", agent_serv_h="What I do for you",
  agent_serv=[("Buyers", "Shortlist from listings and off-market owners, the exact comparable sales, and an honest view on where each price stands."),
              ("Sellers", "Free written valuation from DLD sales, free premium listing, and buyers qualified before they view."),
              ("Investors", "New launches compared with resale in the same community, payment plans and rental yields."),
              ("Owners abroad", "Leasing, resale, furnishing and maintenance handled for you, with updates on WhatsApp.")],
  agent_how_h="How I work", agent_how=["I only take homes I can price with real sales data.", "Every price is confirmed with the owner.", "I qualify every buyer: budget, cash or mortgage, timeline.", "One listing per home. No duplicates, no fake prices."],
  agent_more="View full profile", agent_verify="Verify BRN {brn} on the DLD website",
  about_title="Mark Darsy, Villa Specialist in Dubai (BRN 52456) | FindYourProperty.ae",
)
S["ar"].update(
  agent="وكيلك", agent_role="متخصص الفلل", agent_name="مارك دارسي",
  agent_h="وكيل واحد. كل الفلل.", agent_p="بوابات العقارات تعرض لك آلاف الوكلاء والفيلا نفسها معروضة خمس مرات. هنا تتعامل مع متخصص فلل واحد يعرف كل منزل وكل مالك وكل صفقة حديثة في المجتمعات التي يغطيها.",
  agent_badges=["وسيط مسجل لدى ريرا، رقم الوسيط {brn}", "فلل وتاون هاوس فقط", "العربية والإنجليزية"],
  agent_stats=[("{nc}", "مجتمع فلل نغطيه"), ("{nl}", "منزل على الموقع"), ("يومياً", "متابعة الأسعار والإطلاقات"), ("24 ساعة", "تقييم مكتوب")],
  agent_focus_h="المجتمعات التي أغطيها", agent_serv_h="ماذا أقدم لك",
  agent_serv=[("المشترون", "قائمة مختارة من الإعلانات والملاك غير المعلنين، مع الصفقات المقارنة ورأي صادق في كل سعر."),
              ("البائعون", "تقييم مكتوب مجاني من صفقات الدائرة، وإعلان مميز مجاني، ومشترون مؤهلون قبل المعاينة."),
              ("المستثمرون", "مقارنة الإطلاقات الجديدة مع إعادة البيع في المجتمع نفسه، وخطط الدفع والعائد الإيجاري."),
              ("الملاك في الخارج", "التأجير وإعادة البيع والتأثيث والصيانة نيابة عنك، مع تحديثات على واتساب.")],
  agent_how_h="طريقتي في العمل", agent_how=["أعرض فقط المنازل التي أستطيع تسعيرها بصفقات حقيقية.", "كل سعر مؤكد مع المالك.", "أؤهل كل مشترٍ: الميزانية، نقداً أو تمويل، والتوقيت.", "إعلان واحد لكل منزل. بلا تكرار وبلا أسعار وهمية."],
  agent_more="عرض الملف الكامل", agent_verify="تحقق من رقم الوسيط {brn} على موقع الدائرة",
  about_title="مارك دارسي، متخصص الفلل في دبي (52456) | FindYourProperty.ae",
)

S["en"].update(
  gal_h="Official renders", gal_note="Developer renders from the official brochure, not photos of a specific home for sale.",
  br_h="Brochures and floor plans", br_p="Official developer brochures, floor plans and master plans, made smaller for phones. Free download.",
  br_dl="Download PDF", br_pages="{n} pages, {mb} MB", br_form_h="Get the brochure", br_form_p="Enter your name and WhatsApp number and the download starts straight away. I only use it to send you what you ask for.",
  br_go="Download now", br_lead="Brochure download", brochures="Brochures",
  br_title="Dubai villa brochures and floor plans (PDF) | FindYourProperty.ae",
  br_desc="Download official brochures, villa floor plans and master plans for Palm Jebel Ali, Nad Al Sheba Gardens and The Acres. Free PDFs from Mark Darsy, BRN 52456.",
  br_page_h="Villa brochures and floor plans", br_page_p="Official developer brochures for the villa communities I cover. Each one is compressed for phones. Ask me on WhatsApp for any brochure you can't find here.",
  br_none="Need the brochure for {c}? Ask on WhatsApp and I'll send it.",
)
S["ar"].update(
  gal_h="صور المطور الرسمية", gal_note="تصاميم من الكتيب الرسمي للمطور، وليست صوراً لمنزل معين معروض للبيع.",
  br_h="الكتيبات والمخططات", br_p="كتيبات المطور الرسمية ومخططات الفلل والمخططات العامة، بحجم أصغر للهاتف. تحميل مجاني.",
  br_dl="تحميل PDF", br_pages="{n} صفحة، {mb} ميغابايت", br_form_h="احصل على الكتيب", br_form_p="أدخل اسمك ورقم واتساب ويبدأ التحميل فوراً. أستخدمه فقط لإرسال ما تطلبه.",
  br_go="حمّل الآن", br_lead="تحميل كتيب", brochures="الكتيبات",
  br_title="كتيبات ومخططات فلل دبي (PDF) | FindYourProperty.ae",
  br_desc="حمّل الكتيبات الرسمية ومخططات الفلل والمخططات العامة لنخلة جبل علي وحدائق ند الشبا وذا آكرز. ملفات مجانية من مارك دارسي، 52456.",
  br_page_h="كتيبات ومخططات الفلل", br_page_p="كتيبات المطورين الرسمية لمجتمعات الفلل التي أغطيها، بحجم مناسب للهاتف. اطلب مني على واتساب أي كتيب لا تجده هنا.",
  br_none="تحتاج كتيب {c}؟ اطلبه على واتساب وسأرسله لك.",
)

BUDGETS = [3000000, 5000000, 10000000, 20000000, 50000000]
def short_aed(v, lang):
    m = v / 1e6
    return (f"AED {m:g}M" if lang == "en" else f"{m:g} مليون درهم")

# ---------------------------------------------------------------- URLs
def url(lang, path):
    """site path ('' or 'buy/') -> path from site root, with /ar/ prefix for Arabic."""
    return ("ar/" if lang == "ar" else "") + path
def rel(cur, target):
    """relative link from page at `cur` (root path like 'ar/buy/') to `target`."""
    depth = cur.count("/")
    r = "../" * depth + target
    if PREVIEW and (target == "" or target.endswith("/")): r += "index.html"
    return r or "./"
def absu(path): return f"https://{DOMAIN}/{path}"

# ---------------------------------------------------------------- layout
CSS = r""".opl{font-size:13px;color:var(--ink2);margin:2px 0 4px}.opl b{color:var(--ink)}.opl.big{font-size:15px;margin:6px 0 2px}.gal.g3{grid-template-columns:2fr 1fr}.gal.two{grid-template-columns:1fr 1fr!important}.gal.two img{grid-row:span 2!important;grid-column:auto!important}.hero1{width:100%;aspect-ratio:21/9;object-fit:cover;border-radius:var(--r);display:block}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-auto-rows:170px;gap:10px;margin:8px 0 6px}.gal a{display:block;overflow:hidden;border-radius:12px}.gal a:first-child{grid-row:span 2}.gal img{width:100%;height:100%;object-fit:cover;transition:transform .4s}.gal a:hover img{transform:scale(1.04)}
.brl{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px}.br{display:flex;gap:14px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:inherit;box-shadow:var(--sh);cursor:pointer}.br:hover{border-color:var(--teal)}.br .ic{flex:0 0 42px;height:52px;border-radius:6px;background:#fbe9e7;color:#c0392b;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:12px}.br b{display:block;line-height:1.3}.br small{color:var(--mute)}
dialog.dl{border:0;border-radius:var(--r);padding:0;max-width:420px;width:calc(100% - 32px);box-shadow:0 20px 60px rgba(0,0,0,.3)}dialog.dl::backdrop{background:rgba(10,20,30,.55)}dialog.dl form{padding:24px;margin:0}dialog.dl .x{position:absolute;top:8px;inset-inline-end:10px;background:none;border:0;font-size:24px;cursor:pointer;color:var(--mute)}
.lb{position:fixed;inset:0;background:rgba(0,0,0,.9);display:flex;align-items:center;justify-content:center;z-index:99;cursor:zoom-out}.lb img{max-width:96vw;max-height:92vh;border-radius:8px}
@media(max-width:720px){.gal{grid-template-columns:1fr 1fr;grid-auto-rows:120px}.gal a:first-child{grid-column:span 2;grid-row:span 2}}
.agent{display:grid;grid-template-columns:240px 1fr;gap:32px;align-items:center;margin-top:18px}.agent img{width:240px;height:320px;object-fit:cover;border-radius:var(--r);box-shadow:0 10px 30px rgba(0,0,0,.12)}
.eyebrow{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--teal);font-weight:600}.role{color:var(--gold);font-weight:600;margin:0}
.badges{list-style:none;padding:0;margin:12px 0 0;display:flex;flex-wrap:wrap;gap:8px}.badges li{background:var(--sand);border-radius:999px;padding:6px 12px;font-size:14px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:26px}.stats div{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:16px;text-align:center}.stats b{display:block;font-size:26px;color:var(--teal)}.stats span{font-size:14px;color:var(--mute)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.chip{border:1px solid var(--line);border-radius:999px;padding:7px 14px;text-decoration:none;color:var(--ink);background:var(--card)}.chip:hover{border-color:var(--teal)}
.lay{grid-template-columns:1.6fr 1fr}@media(max-width:860px){.lay{grid-template-columns:1fr}}
.how{padding-inline-start:20px}.how li{margin:8px 0}
.amini{display:flex;gap:12px;align-items:center;text-decoration:none;color:inherit;border-top:1px solid var(--line);padding-top:14px;margin:14px 0}.amini img{width:52px;height:52px;border-radius:50%;object-fit:cover;object-position:top}.amini small{display:block;color:var(--mute)}
@media(max-width:760px){.agent{grid-template-columns:1fr;gap:18px;text-align:center}.agent img{width:180px;height:240px;margin:0 auto}.badges{justify-content:center}.agent p[style*="flex"]{justify-content:center}.stats{grid-template-columns:1fr 1fr}}

:root{--ink:#0f2329;--ink2:#3b4f55;--mute:#6b7c80;--line:#e3ddd2;--bg:#fbf8f3;--card:#fff;--sand:#f3ece0;--teal:#0b6e69;--teal2:#095a56;--gold:#b98a3e;--ok:#1d7a46;--r:14px;--sh:0 1px 2px rgba(15,35,41,.06),0 8px 24px rgba(15,35,41,.06)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--ink:#eef2f1;--ink2:#c3cdcc;--mute:#94a3a3;--line:#2a3a3e;--bg:#0d1a1e;--card:#13252a;--sand:#18302f;--teal:#3fb3a9;--teal2:#5cc6bc;--gold:#d8ae68}}
:root[data-theme=dark]{--ink:#eef2f1;--ink2:#c3cdcc;--mute:#94a3a3;--line:#2a3a3e;--bg:#0d1a1e;--card:#13252a;--sand:#18302f;--teal:#3fb3a9;--teal2:#5cc6bc;--gold:#d8ae68}
@font-face{font-family:Inter;font-weight:400;font-display:swap;src:url(FONTS/inter-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Inter;font-weight:500;font-display:swap;src:url(FONTS/inter-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:Inter;font-weight:600;font-display:swap;src:url(FONTS/inter-latin-600-normal.woff2) format("woff2")}
@font-face{font-family:Cormorant;font-weight:600;font-display:swap;src:url(FONTS/cormorant-garamond-latin-600-normal.woff2) format("woff2")}
@font-face{font-family:Cormorant;font-weight:600;font-style:italic;font-display:swap;src:url(FONTS/cormorant-garamond-latin-600-italic.woff2) format("woff2")}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,-apple-system,Segoe UI,sans-serif}
[dir=rtl] body,[dir=rtl] input,[dir=rtl] select,[dir=rtl] textarea,[dir=rtl] button{font-family:"IBM Plex Sans Arabic",Inter,system-ui,sans-serif}
a{color:var(--teal)}img{max-width:100%;display:block}
.w{max-width:1180px;margin:0 auto;padding:0 16px}
h1,h2,h3{line-height:1.15;margin:0 0 .5em;letter-spacing:-.01em}
h1{font-size:clamp(34px,5.4vw,58px);font-weight:600}h2{font-size:clamp(26px,3.4vw,38px);font-weight:600}h3{font-size:19px;font-weight:600}
h1 em,h2 em{font-family:Cormorant,Georgia,serif;font-style:italic;font-weight:600;color:var(--gold);font-size:1.08em}
[dir=rtl] h1 em,[dir=rtl] h2 em{font-family:inherit;font-style:normal}
.lead{font-size:18px;color:var(--ink2);max-width:640px}.mute{color:var(--mute)}.sm{font-size:13.5px}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
header.top .w{display:flex;align-items:center;gap:18px;height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:600;font-size:17px;white-space:nowrap}
.logo b{color:var(--teal)}.logo svg{flex:none}
nav.main{display:flex;gap:4px;margin-inline-start:auto;align-items:center}
nav.main a{color:var(--ink2);text-decoration:none;font-size:14.5px;padding:8px 10px;border-radius:8px}nav.main a:hover,nav.main a.on{background:var(--sand);color:var(--ink)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border:0;border-radius:10px;padding:12px 18px;font:600 15px/1 inherit;text-decoration:none;cursor:pointer;background:var(--teal);color:#fff;font-family:inherit}
.btn:hover{background:var(--teal2)}.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--line)}.btn.wa{background:#1fa855}.btn.sm{padding:9px 13px;font-size:14px}
.menu{display:none;background:none;border:1px solid var(--line);border-radius:8px;padding:8px 10px;color:var(--ink);margin-inline-start:auto}
@media(max-width:900px){nav.main{display:none;position:absolute;top:64px;inset-inline:0;background:var(--bg);flex-direction:column;align-items:stretch;padding:8px 16px 16px;border-bottom:1px solid var(--line)}nav.main.open{display:flex}.menu{display:block}header.top .hide-m{display:none}}
.hero{padding:56px 0 34px;background:radial-gradient(1200px 400px at 85% -10%,color-mix(in srgb,var(--teal) 14%,transparent),transparent),var(--bg)}
.search{margin-top:26px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:10px;display:grid;grid-template-columns:2fr 1.3fr 1fr 1.2fr auto;gap:8px;box-shadow:var(--sh)}
.search select,.f input,.f select,.f textarea{width:100%;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:10px;padding:12px;font:15px inherit;font-family:inherit}
.search select{border:0;background:var(--sand)}
@media(max-width:800px){.search{grid-template-columns:1fr 1fr}.search .btn,.search select:first-child{grid-column:1/-1}}
.trust{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:20px;padding:0;list-style:none;color:var(--ink2);font-size:14px}
.trust li:before{content:"✓";color:var(--ok);font-weight:700;margin-inline-end:7px}
section{padding:56px 0}section.alt{background:var(--sand)}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.g2{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
@media(max-width:860px){.g3,.g2{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:22px;box-shadow:var(--sh)}
.card p{margin:.3em 0 0;color:var(--ink2)}
.hd{display:flex;justify-content:space-between;align-items:end;gap:16px;margin-bottom:22px;flex-wrap:wrap}
.lst{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.lc{background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;box-shadow:var(--sh);display:flex;flex-direction:column;text-decoration:none;color:inherit;transition:transform .15s}
.lc:hover{transform:translateY(-2px)}
.ph{aspect-ratio:4/3;background:linear-gradient(135deg,color-mix(in srgb,var(--teal) 30%,var(--sand)),var(--sand));position:relative;display:flex;align-items:center;justify-content:center;color:var(--ink2);font-size:13px}
.ph img{width:100%;height:100%;object-fit:cover;position:absolute;inset:0}
.tag{position:absolute;top:10px;inset-inline-start:10px;background:rgba(15,35,41,.82);color:#fff;font-size:12px;padding:4px 9px;border-radius:99px;z-index:1}
.lc .b{padding:16px 18px 18px;display:flex;flex-direction:column;gap:6px;flex:1}
.price{font-weight:600;font-size:21px}.price.por{font-size:16px;color:var(--ink2)}
.meta{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:14px;color:var(--ink2)}
.permit{font-size:12px;color:var(--ok)}.permit.p{color:var(--gold)}
.cc{background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;text-decoration:none;color:inherit;box-shadow:var(--sh);display:flex;flex-direction:column}
.cc .ph{aspect-ratio:16/9}.cc .b{padding:16px 18px}.cc small{color:var(--mute)}.cc .gd{margin-top:8px;font-size:14px;color:var(--teal);font-weight:500}
.f{display:grid;gap:12px}.f .row{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:600px){.f .row{grid-template-columns:1fr}}
.f label{font-size:13.5px;color:var(--ink2);display:grid;gap:5px}
.ok{background:color-mix(in srgb,var(--ok) 12%,var(--card));border:1px solid var(--ok);color:var(--ink);padding:12px;border-radius:10px}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}.filters select{flex:1 1 160px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:10px;padding:11px;font:15px inherit;font-family:inherit}
table.t{width:100%;border-collapse:collapse;background:var(--card);border-radius:var(--r);overflow:hidden;font-size:15px}
table.t th,table.t td{padding:12px 14px;border-bottom:1px solid var(--line);text-align:start;vertical-align:top}table.t th{background:var(--sand);font-weight:600;font-size:13.5px}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r)}
details{border-bottom:1px solid var(--line);padding:14px 0}summary{cursor:pointer;font-weight:600}details p{color:var(--ink2);margin:.6em 0 0}
.crumb{font-size:13.5px;color:var(--mute);margin-bottom:14px}.crumb a{color:var(--mute)}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;grid-auto-rows:180px;gap:8px;border-radius:var(--r);overflow:hidden}
.gal img{width:100%;height:100%;object-fit:cover}.gal img:first-child{grid-row:span 2}
@media(max-width:700px){.gal{grid-template-columns:1fr 1fr;grid-auto-rows:140px}.gal img:first-child{grid-column:1/-1}}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}.facts div{background:var(--sand);border-radius:12px;padding:12px}.facts b{display:block;font-size:19px}.facts span{font-size:13px;color:var(--ink2)}
@media(max-width:600px){.facts{grid-template-columns:1fr 1fr}}
.side{position:sticky;top:80px}
.steps{counter-reset:s;display:grid;gap:14px}.steps .card{display:flex;gap:14px}.steps .n{width:34px;height:34px;flex:none;border-radius:50%;background:var(--teal);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:600}
.out{font-size:28px;font-weight:600}.kv{display:flex;justify-content:space-between;gap:10px;padding:9px 0;border-bottom:1px dashed var(--line);font-size:15px}.kv.t{border:0;font-weight:600;font-size:18px}
footer{background:#0f2329;color:#c7d2d1;padding:44px 0 30px;font-size:14px}footer a{color:#e8eeed;text-decoration:none}footer .cols{display:grid;grid-template-columns:2fr 1fr 1fr;gap:24px}@media(max-width:700px){footer .cols{grid-template-columns:1fr}}
footer h4{color:#fff;margin:0 0 10px;font-size:14px}footer ul{list-style:none;padding:0;margin:0;display:grid;gap:7px}
.float{position:fixed;bottom:16px;inset-inline-end:16px;z-index:30;border-radius:99px;box-shadow:0 6px 20px rgba(0,0,0,.2)}
.empty{padding:26px;text-align:center}
[hidden]{display:none!important}
"""

JS = r"""
(function(){
var C=window.FYP;
var m=document.querySelector('.menu');if(m)m.onclick=function(){document.querySelector('nav.main').classList.toggle('open')};
function wa(t){return C.wa+'?text='+encodeURIComponent(t)}
document.querySelectorAll('form[data-lead]').forEach(function(f){f.addEventListener('submit',function(e){
 e.preventDefault();var lines=[f.dataset.lead+' ('+C.domain+')'],d={_subject:C.domain+': '+f.dataset.lead,_template:'table',page:location.href};
 f.querySelectorAll('[name]').forEach(function(el){if(!el.value)return;d[el.name]=el.value;lines.push((el.dataset.l||el.name)+': '+el.value)});
 try{fetch(C.fs,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d),keepalive:true}).catch(function(){})}catch(x){}
 if(window.gtag)gtag('event','generate_lead',{form:f.dataset.lead});
 window.open(wa(lines.join('\n')),'_blank');var ok=f.querySelector('.ok');if(ok)ok.hidden=false;
})});

// brochure download: name + WhatsApp once, then the file
var dlg=document.getElementById('dlg'),pend=null;
function getf(h){var a=document.createElement('a');a.href=h;a.download='';a.target='_blank';document.body.appendChild(a);a.click();a.remove();if(window.gtag)gtag('event','file_download',{file_name:h})}
document.querySelectorAll('a[data-br]').forEach(function(a){a.addEventListener('click',function(e){
 var ok=false;try{ok=localStorage.getItem('fyp_br')=='1'}catch(x){}
 if(ok||!dlg||!dlg.showModal)return;e.preventDefault();pend=a;dlg.querySelector('[name=brochure]').value=a.dataset.br;dlg.showModal()})});
if(dlg){dlg.querySelector('.x').onclick=function(){dlg.close()};dlg.querySelector('form').addEventListener('submit',function(e){e.preventDefault();var f=e.target,d={_subject:C.domain+': '+f.dataset.dl,_template:'table',page:location.href};
 f.querySelectorAll('[name]').forEach(function(el){if(el.value)d[el.name]=el.value});
 try{fetch(C.fs,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d),keepalive:true}).catch(function(){})}catch(x){}
 try{localStorage.setItem('fyp_br','1')}catch(x){}if(window.gtag)gtag('event','generate_lead',{form:'brochure'});dlg.close();if(pend)getf(pend.href)})}
// gallery lightbox
document.querySelectorAll('.gal a').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var d=document.createElement('div');d.className='lb';d.innerHTML='<img alt="">';d.firstChild.src=a.href;d.onclick=function(){d.remove()};document.body.appendChild(d)})});
// search page
var L=document.getElementById('lst');
if(L){var sel={c:'fc',t:'ft',b:'fb',max:'fm'},q=new URLSearchParams(location.search);
 Object.keys(sel).forEach(function(k){var el=document.getElementById(sel[k]);if(q.get(k))el.value=q.get(k);el.onchange=run});
 document.getElementById('freset').onclick=function(){Object.keys(sel).forEach(function(k){document.getElementById(sel[k]).value=''});run()};
 function run(){var v={},p=new URLSearchParams();Object.keys(sel).forEach(function(k){v[k]=document.getElementById(sel[k]).value;if(v[k])p.set(k,v[k])});
  history.replaceState(null,'',location.pathname+(p.toString()?'?'+p:''));var n=0;
  L.querySelectorAll('.lc').forEach(function(c){var d=c.dataset,s=(!v.c||d.c==v.c)&&(!v.t||d.t==v.t)&&(!v.b||+d.b>=+v.b)&&(!v.max||!d.p||+d.p<=+v.max);c.hidden=!s;if(s)n++});
  document.getElementById('cnt').textContent=C.results.replace('{n}',n);document.getElementById('none').hidden=n>0;
  var r=document.getElementById('nreq');if(r){var o=document.getElementById('fc'),t=[C.reqLabel];if(v.c)t.push(o.options[o.selectedIndex].text);if(v.t)t.push(v.t);if(v.b)t.push(v.b+'+ beds');if(v.max)t.push('max AED '+(+v.max).toLocaleString());r.href=wa(t.join(', '))}}
 run();}
// buying costs
var cp=document.getElementById('cp');
if(cp){var ids=['cp','cm','cd'];ids.forEach(function(i){document.getElementById(i).oninput=calc});
 function n(x){return 'AED '+Math.round(x).toLocaleString('en-US')}
 function calc(){var P=+cp.value.replace(/[^0-9.]/g,'')||0,M=document.getElementById('cm').checked,D=(+document.getElementById('cd').value||20)/100;
  document.getElementById('cdw').hidden=!M;var loan=M?P*(1-D):0;
  var r=[P*.04,580,P>=500000?4200:2100,P*.02*1.05,M?loan*.0025+290:0,M?loan*.01*1.05:0,M?3150:0];
  document.querySelectorAll('[data-c]').forEach(function(el,i){el.textContent=n(r[i]);el.parentNode.hidden=!M&&i>=4});
  var fees=r.reduce(function(a,b){return a+b},0);document.getElementById('ctot').textContent=n(fees+(M?P*D:P));document.getElementById('cfee').textContent=n(fees)}
 calc();}
var mp=document.getElementById('mp');
if(mp){['mp','md','mr','my'].forEach(function(i){document.getElementById(i).oninput=mc});
 function mc(){var P=+mp.value.replace(/[^0-9.]/g,'')||0,D=(+document.getElementById('md').value||0)/100,R=(+document.getElementById('mr').value||0)/1200,Y=(+document.getElementById('my').value||25)*12,L=P*(1-D);
  var pm=R?L*R/(1-Math.pow(1+R,-Y)):L/Y;document.getElementById('mo').textContent='AED '+Math.round(pm).toLocaleString('en-US');
  document.getElementById('ml').textContent='AED '+Math.round(L).toLocaleString('en-US');document.getElementById('mdp').textContent='AED '+Math.round(P*D).toLocaleString('en-US')}
 mc();}
})();
"""

LOGO = ('<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#0b6e69"/>'
        '<path d="M7 16.5 16 9l9 7.5V25a1 1 0 0 1-1 1h-5v-6h-6v6H8a1 1 0 0 1-1-1z" fill="#fff"/><circle cx="22.5" cy="9.5" r="3" fill="#d8ae68"/></svg>')

def page(lang, path, title, desc, body, schema=None, alt=True, active=""):
    t = S[lang]; other = "en" if lang == "ar" else "ar"
    base = path[3:] if path.startswith("ar/") else path
    nav = [("buy/", t["buy"], "buy"), ("communities/", t["communities"], "communities"), ("sell/", t["sell"], "sell"),
           ("new-projects/", t["projects"], "projects"), ("dubai-villa-prices/", t["prices"], "prices"), ("tools/buying-costs/", t["tools"], "tools"), ("about/", t["agent"], "about")]
    navh = "".join(f'<a href="{rel(path, url(lang, p))}"{" class=on" if k == active else ""}>{esc(lbl)}</a>' for p, lbl, k in nav)
    navh += f'<a href="{rel(path, url(other, base))}" hreflang="{other}" lang="{other}">{t["lang_other"]}</a>'
    robots = "index,follow" if LIVE else "noindex,nofollow"
    hreflang = (f'<link rel="alternate" hreflang="en" href="{absu(base)}"><link rel="alternate" hreflang="ar" href="{absu("ar/" + base)}">'
                f'<link rel="alternate" hreflang="x-default" href="{absu(base)}">') if alt else ""
    org = {"@context": "https://schema.org", "@type": "RealEstateAgent", "name": "Mark Darsy, FindYourProperty.ae", "url": absu(""),
           "telephone": TEL, "areaServed": "Dubai", "identifier": f"BRN {BRN}", "address": {"@type": "PostalAddress", "addressLocality": "Dubai", "addressCountry": "AE"},
           "employee": {"@type": "Person", "name": "Mark Darsy", "jobTitle": "Villa specialist, RERA-registered broker", "identifier": f"BRN {BRN}"},
           "knowsAbout": ["Dubai villas", "Dubai townhouses", "Palm Jebel Ali", "Palm Jumeirah", "Off-plan resale", "DLD transfer fees"],
           "availableLanguage": ["English", "Arabic"], "priceRange": "AED 2M - 50M+"}
    schemas = [org] + (schema or [])
    sj = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script><script>window.dataLayer=window.dataLayer||[];'
          f'function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA4_ID}");</script>') if GA4_ID else ""
    font_ar = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
               '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap" rel="stylesheet">') if lang == "ar" else ""
    cfg = json.dumps({"wa": WA, "fs": FORMSUBMIT, "domain": DOMAIN, "results": t["results"], "reqLabel": t["lead_req"]}, ensure_ascii=False)
    css = CSS.replace("FONTS/", rel(path, "fonts/"))
    foot_comm = "".join(f'<li><a href="{rel(path, url(lang, "communities/" + c["slug"] + "/"))}">{esc(c["name"] if lang == "en" else c["ar"])}</a></li>' for c in COMMUNITIES[:6])
    return f"""<!doctype html>
<html lang="{lang}" dir="{"rtl" if lang == "ar" else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="base-uri 'self'; object-src 'none'; upgrade-insecure-requests"><meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="{robots}">
<link rel="canonical" href="{absu(path)}">{hreflang}
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{absu(path)}"><meta property="og:site_name" content="FindYourProperty.ae"><meta property="og:image" content="{absu(OG_IMG)}"><meta name="twitter:card" content="summary_large_image"><meta property="og:locale" content="{"ar_AE" if lang == "ar" else "en_AE"}">
<meta name="theme-color" content="#0b6e69"><link rel="icon" href="{rel(path, "favicon.svg")}" type="image/svg+xml">{font_ar}
<style>{css}</style>{ga}{sj}</head><body>
<header class="top"><div class="w"><a class="logo" href="{rel(path, url(lang, ""))}">{LOGO}<span>FindYour<b>Property</b>.ae</span></a>
<button class="menu" aria-label="Menu">☰</button><nav class="main">{navh}</nav>
<a class="btn wa sm hide-m" href="{WA}">{t["wa"]}</a></div></header>
<main>{body}</main>
<footer><div class="w"><div class="cols"><div><a class="logo" style="color:#fff" href="{rel(path, url(lang, ""))}">{LOGO}<span>FindYourProperty.ae</span></a><p>{esc(t["foot_p"])}</p>
<p>{esc(t["rights"].format(brn=BRN))} · <a href="tel:{TEL}" dir="ltr">{PHONE}</a></p></div>
<div><h4>{esc(t["communities"])}</h4><ul>{foot_comm}</ul></div>
<div><h4>FindYourProperty.ae</h4><ul><li><a href="{rel(path, url(lang, "buy/"))}">{esc(t["buy"])}</a></li><li><a href="{rel(path, url(lang, "sell/"))}">{esc(t["sell"])}</a></li><li><a href="{rel(path, url(lang, "request/"))}">{esc(t["request"])}</a></li><li><a href="{rel(path, url(lang, "new-projects/"))}">{esc(t["projects"])}</a></li><li><a href="{rel(path, url(lang, "brochures/"))}">{esc(t["brochures"])}</a></li><li><a href="{rel(path, url(lang, "dubai-villa-prices/"))}">{esc(t["market_h"])}</a></li><li><a href="{rel(path, "guides/buying-a-villa-in-dubai/")}">{esc(S["en"]["guide_t"])}</a></li><li><a href="{rel(path, url(lang, "tools/buying-costs/"))}">{esc(t["cost_t"])}</a></li><li><a href="{rel(path, url(lang, "tools/mortgage/"))}">{esc(t["mort_t"])}</a></li><li><a href="{rel(path, url(lang, "about/"))}">{esc(t["about"])}</a></li><li><a href="{rel(path, "privacy/")}">{esc(t["privacy"])}</a></li></ul></div></div></div></footer>
<a class="btn wa float" href="{WA}" aria-label="WhatsApp">{t["wa"]}</a>{dl_dialog(lang) if 'data-br=' in body else ""}
<script>window.FYP={cfg};</script><script>{JS}</script></body></html>"""

# ---------------------------------------------------------------- pieces
def cname(c, lang): return c["name"] if lang == "en" else c["ar"]
def comm_opts(lang, sel=""):
    return "".join(f'<option value="{c["slug"]}"{" selected" if c["slug"] == sel else ""}>{esc(cname(c, lang))}</option>' for c in COMMUNITIES)

def lead_form(lang, kind, community="", extra_note=""):
    t = S[lang]
    lead = {"value": t["lead_value"], "req": t["lead_req"]}[kind]
    def inp(n, lbl, typ="text", req=False): return f'<label>{esc(lbl)}<input name="{n}" data-l="{esc(lbl)}" type="{typ}"{" required" if req else ""}></label>'
    def sel(n, lbl, opts): return f'<label>{esc(lbl)}<select name="{n}" data-l="{esc(lbl)}">' + "".join(f'<option>{esc(o)}</option>' for o in opts) + "</select></label>"
    comm = f'<label>{esc(t["community"])}<select name="community" data-l="{esc(t["community"])}">' + comm_opts(lang, community) + "</select></label>"
    typ = sel("type", t["type"], [t["villa"], t["townhouse"]])
    beds = sel("beds", t["beds"], ["3", "4", "5", "6", "7+"])
    if kind == "value":
        rows = (f'<div class="row">{comm}{typ}</div><div class="row">{beds}{inp("bua", t["size"])}</div>'
                f'<div class="row">{sel("plan", t["plan"], [t["plan_sell"], t["plan_rent"], t["plan_both"]])}{inp("email", t["email"], "email")}</div>')
        cta = t["owner_cta"]
    else:
        rows = (f'<div class="row">{comm}{typ}</div><div class="row">{beds}{sel("budget", t["budget"], [short_aed(b, lang) for b in BUDGETS])}</div>'
                f'<div class="row">{sel("pay", t["pay"], [t["cash"], t["mortgage"]])}{sel("timeline", t["timeline"], [t["t_now"], t["t_3m"], t["t_later"]])}</div>')
        cta = t["req_cta"]
    return (f'<form class="f card" data-lead="{esc(lead)}"><div class="row">{inp("name", t["name"], req=True)}{inp("phone", t["phone"], "tel", True)}</div>{rows}'
            f'<label>{esc(t["notes"])}<textarea name="notes" data-l="{esc(t["notes"])}" rows="2"></textarea></label>'
            f'<button class="btn" type="submit">{esc(cta)}</button><div class="ok" hidden>{esc(t["sent"])}</div>'
            f'<p class="sm mute" style="margin:0">{esc(t["by"].format(brn=BRN))}</p></form>')

def lslug(l): return l["id"].lower()
MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
def tlabel(t, typ): return {"Villa": t["villa"], "Townhouse": t["townhouse"], "Apartment": t["apartment"]}.get(typ, typ)
def fdate(d, lang):
    y, m = int(d[:4]), int(d[5:7])
    return f'{["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"][m-1]} {y}' if lang == "en" else f"{MONTHS_AR[m-1]} {y}"
def op_line(lang, l, big=False):
    if not (l.get("op") and l.get("op_date")): return ""
    t = S[lang]
    return f'<div class="opl{" big" if big else ""}">{esc(t["op_h"])} <b dir="ltr">{aed(l["op"])}</b> <small>({esc(fdate(l["op_date"], lang))})</small></div>'
def ho_label(l, lang):
    ym = l["ho_ym"]
    if "-Q" in ym:
        y, q = ym.split("-Q"); return f"Q{q} {y}" if lang == "en" else f"الربع {q} {y}"
    return fdate(ym + "-01", lang)
def ho_line(lang, l, big=False):
    if not l.get("ho_ym"): return ""
    t = S[lang]
    h = f'<div class="opl ho{" big" if big else ""}">{esc(t["ho_h"])} <b>{esc(ho_label(l, lang))}</b> <small>({esc(t["ho_est"])})</small></div>'
    if l.get("pct"):
        amt = f' · <b dir="ltr">{aed(l["op"] * l["pct"] / 100)}</b>' if l.get("op") else ""
        h += f'<div class="opl ho{" big" if big else ""}">{esc(t["onho_h"])} <b>{l["pct"]}%</b> <small>{esc(t["of_op"])}</small>{amt}</div>'
    return h
def lmeta(t, l):
    apt = l["type"] == "Apartment"; m = []
    if l.get("beds"): m.append(f'{l["beds"]} {t["bed_s"]}')
    if l.get("baths"): m.append(f'{l["baths"]} {t["bath_s"]}')
    if l.get("bua"): m.append(f'{l["bua"]:,} {t["size_s"] if apt else t["sqft"]}')
    if l.get("plot") and not apt: m.append(f'{l["plot"]:,} {t["plot_s"]}')
    return m
def listing_card(lang, cur, l):
    t = S[lang]; c = CBY[l["community"]]
    show = show_price(l)
    img = (f'<img src="{rel(cur, "img/" + l["photos"][0])}" alt="{esc(l["title"])}, {esc(c["name"])}" loading="lazy">' if l["photos"]
           else esc(t["photos_req"]))
    price = f'<div class="price">{aed(l["price"])}</div>' if show else f'<div class="price por">{esc(t["por"])}</div>'
    permit = (f'<div class="permit">✓ {esc(t["permit_ok"])}</div>' if has_permit(l) else f'<div class="permit p">{esc(t["permit_pending"])}</div>' if not show else "")
    price += op_line(lang, l) + ho_line(lang, l)
    meta = lmeta(t, l)
    typ = tlabel(t, l["type"])
    dp = f' data-p="{l["price"]}"' if show else ""
    return (f'<a class="lc" href="{rel(cur, url(lang, "property/" + lslug(l) + "/"))}" data-c="{l["community"]}" data-t="{l["type"]}" data-b="{l.get("beds") or ""}"{dp}>'
            f'<div class="ph"><span class="tag">{esc(l["status"] if lang == "en" else l["status_ar"])}</span>{img}</div>'
            f'<div class="b">{price}<strong>{esc(l["title"] if lang == "en" else l["title_ar"])}</strong>'
            f'<div class="meta"><span>{esc(typ)}</span>{"".join(f"<span>{esc(x)}</span>" for x in meta)}</div>'
            f'<div class="mute sm">{esc(cname(c, lang))}</div>{permit}</div></a>')

def guide_line(c, lang):
    t = S[lang]
    if c.get("guide"):
        g = c["guide"][0]
        return f'{esc(g[0] if lang == "en" else g[1])}: {esc(g[2])}'
    return esc(t["ask_guide"])

def comm_card(lang, cur, c):
    t = S[lang]
    img = f'<img src="{rel(cur, "img/" + c["img"])}" alt="{esc(c["name"])}" loading="lazy">' if c.get("img") else f'<span style="font-size:22px;font-weight:600;color:var(--ink)">{esc(cname(c, lang))}</span>'
    return (f'<a class="cc" href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}"><div class="ph">{img}</div><div class="b">'
            f'<h3 style="margin:0">{esc(cname(c, lang))}</h3><small>{esc(c["dev"])} · {esc(c["types"] if lang == "en" else c["types_ar"])}</small>'
            f'<div class="gd">{guide_line(c, lang)}</div></div></a>')

def faq_schema(qs): return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
def crumbs_schema(items): return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}
def crumbs(lang, cur, items):
    return '<div class="crumb">' + " › ".join(f'<a href="{rel(cur, p)}">{esc(n)}</a>' for n, p in items[:-1]) + f' › {esc(items[-1][0])}</div>'
def faqs_html(qs): return "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in qs)

# ---------------------------------------------------------------- pages
def p_home(lang):
    t = S[lang]; cur = url(lang, "")
    budgets = "".join(f'<option value="{b}">{esc(t["up_to"].format(v=short_aed(b, lang)))}</option>' for b in BUDGETS)
    beds = "".join(f'<option value="{n}">{esc(t["beds_n"].format(n=n))}</option>' for n in (3, 4, 5, 6))
    feat = "".join(listing_card(lang, cur, l) for l in sorted(LISTINGS, key=lambda l: (-len(l["photos"]), -l["price"]))[:6])
    comms = "".join(comm_card(lang, cur, c) for c in COMMUNITIES[:9])
    why = "".join(f'<div class="card"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in t["why"])
    body = f"""
<section class="hero"><div class="w"><h1>{t["hero_h"]}</h1><p class="lead">{esc(t["hero_p"])}</p>
<form class="search" action="{rel(cur, url(lang, "buy/"))}" method="get" role="search">
<select name="c" aria-label="{esc(t["community"])}"><option value="">{esc(t["any_comm"])}</option>{comm_opts(lang)}</select>
<select name="t" aria-label="{esc(t["type"])}"><option value="">{esc(t["any_type"])}</option><option value="Villa">{esc(t["villa"])}</option><option value="Townhouse">{esc(t["townhouse"])}</option></select>
<select name="b" aria-label="{esc(t["beds"])}"><option value="">{esc(t["any_beds"])}</option>{beds}</select>
<select name="max" aria-label="{esc(t["budget"])}"><option value="">{esc(t["any_budget"])}</option>{budgets}</select>
<button class="btn" type="submit">{esc(t["search"])}</button></form>
<ul class="trust">{"".join(f"<li>{esc(x)}</li>" for x in t["trust"])}</ul></div></section>
<section><div class="w"><h2>{esc(t["why_h"])}</h2><div class="g3" style="margin-top:20px">{why}</div></div></section>
<section class="alt"><div class="w">{agent_card(lang, cur)}{agent_stats(lang)}</div></section>
<section><div class="w"><div class="hd"><h2 style="margin:0">{esc(t["featured"])}</h2><a class="btn ghost" href="{rel(cur, url(lang, "buy/"))}">{esc(t["see_all"])}</a></div><div class="lst">{feat}</div></div></section>
<section><div class="w"><div class="hd"><div><h2 style="margin:0">{esc(t["comm_h"])}</h2><p class="mute" style="margin:6px 0 0">{esc(t["comm_p"])}</p></div><a class="btn ghost" href="{rel(cur, url(lang, "communities/"))}">{esc(t["communities"])}</a></div><div class="lst">{comms}</div></div></section>
<section class="alt" id="owners"><div class="w g2"><div><h2>{esc(t["owner_h"])}</h2><p class="lead">{esc(t["owner_p"])}</p></div>{lead_form(lang, "value")}</div></section>
<section><div class="w g2"><div><h2>{esc(t["req_h"])}</h2><p class="lead">{esc(t["req_p"])}</p></div>{lead_form(lang, "req")}</div></section>
<section class="alt"><div class="w"><h2>{esc(t["tools_h"])}</h2><div class="g2" style="margin-top:18px">
<a class="card" style="text-decoration:none;color:inherit" href="{rel(cur, url(lang, "tools/buying-costs/"))}"><h3>{esc(t["cost_t"])} →</h3><p>{esc(t["cost_p"])}</p></a>
<a class="card" style="text-decoration:none;color:inherit" href="{rel(cur, url(lang, "tools/mortgage/"))}"><h3>{esc(t["mort_t"])} →</h3><p>{esc(t["mort_p"])}</p></a></div></div></section>
<section><div class="w" style="max-width:820px"><h2>{esc(t["faq_h"])}</h2>{faqs_html(t["faqs"])}</div></section>"""
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": "FindYourProperty.ae", "url": absu(""),
            "potentialAction": {"@type": "SearchAction", "target": absu("buy/") + "?c={community}", "query-input": "required name=community"}}
    return page(lang, cur, t["home_title"], t["home_desc"], body, [site, faq_schema(t["faqs"])])

def p_buy(lang):
    t = S[lang]; cur = url(lang, "buy/")
    budgets = "".join(f'<option value="{b}">{esc(t["up_to"].format(v=short_aed(b, lang)))}</option>' for b in BUDGETS)
    beds = "".join(f'<option value="{n}">{esc(t["beds_n"].format(n=n))}</option>' for n in (3, 4, 5, 6))
    beds = "".join(f'<option value="{n}">{esc(t["beds_n"].format(n=n))}</option>' for n in (1, 2, 3, 4, 5, 6))
    cards = "".join(listing_card(lang, cur, l) for l in LISTINGS)
    xopts = (f'<optgroup label="{esc(t["other_areas"])}">' + "".join(f'<option value="{k}">{esc(cname(v, lang))}</option>' for k, v in sorted(EXTRA_AREAS.items(), key=lambda kv: kv[1]["name"])) + "</optgroup>") if EXTRA_AREAS else ""
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["buy"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["buy_title"].split(" | ")[0])}</h1>
<div class="filters"><select id="fc"><option value="">{esc(t["any_comm"])}</option>{comm_opts(lang)}{xopts}</select>
<select id="ft"><option value="">{esc(t["any_type"])}</option><option value="Villa">{esc(t["villa"])}</option><option value="Townhouse">{esc(t["townhouse"])}</option><option value="Apartment">{esc(t["apartment"])}</option></select>
<select id="fb"><option value="">{esc(t["any_beds"])}</option>{beds}</select><select id="fm"><option value="">{esc(t["any_budget"])}</option>{budgets}</select>
<button class="btn ghost" id="freset" type="button">{esc(t["reset"])}</button></div>
<p class="mute" id="cnt"></p><div class="lst" id="lst">{cards}</div>
<div class="card empty" id="none" hidden><p>{esc(t["none"])}</p><p><a class="btn wa" id="nreq" href="{WA}">{esc(t["req_cta"])}</a></p></div>
</div></section>
<section class="alt"><div class="w g2"><div><h2>{esc(t["req_h"])}</h2><p class="lead">{esc(t["req_p"])}</p></div>{lead_form(lang, "req")}</div></section>"""
    il = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": absu(url(lang, "property/" + lslug(l) + "/"))} for i, l in enumerate(LISTINGS)]}
    return page(lang, cur, t["buy_title"], t["buy_desc"], body, [il, crumbs_schema([(t["home"], url(lang, "")), (t["buy"], cur)])], active="buy")

def p_listing(lang, l):
    t = S[lang]; c = CBY[l["community"]]; cur = url(lang, f"property/{lslug(l)}/")
    title_l = l["title"] if lang == "en" else l["title_ar"]
    name = f'{title_l}, {cname(c, lang)}'
    show = show_price(l); apt = l["type"] == "Apartment"; cp = is_page(c)
    gal = (f'<img class="hero1" src="{rel(cur, "img/" + l["photos"][0])}" alt="{esc(l["title"])}, {esc(c["name"])}">' if len(l["photos"]) == 1 else f'<div class="gal{" two" if len(l["photos"]) == 2 else ""}">' + "".join(f'<img src="{rel(cur, "img/" + p)}" alt="{esc(l["title"])}, photo {i + 1}" loading="{"eager" if i == 0 else "lazy"}">' for i, p in enumerate(l["photos"][:3 if len(l["photos"]) == 4 else 5])) + "</div>") if l["photos"] else f'<div class="ph" style="border-radius:var(--r);aspect-ratio:21/9">{esc(t["photos_req"])}</div>'
    facts = []
    if l.get("beds"): facts.append((str(l["beds"]), t["bed_s"]))
    if l.get("baths"): facts.append((str(l["baths"]), t["bath_s"]))
    if l.get("bua"): facts.append((f'{l["bua"]:,}', t["size_s"] if apt else t["sqft"]))
    if l.get("plot") and not apt: facts.append((f'{l["plot"]:,}', t["plot_s"]))
    facts_h = '<div class="facts">' + "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in facts) + "</div>"
    price = (f'<div class="price" style="font-size:30px">{aed(l["price"])}</div>' if show else f'<div class="price por" style="font-size:20px">{esc(t["por"])}</div>') + op_line(lang, l, True) + ho_line(lang, l, True)
    permit = ""
    if l.get("permit_qr"): permit = f'<div style="display:flex;gap:12px;align-items:center;margin-top:12px"><img src="{rel(cur, "img/" + l["permit_qr"])}" alt="DLD advertising permit QR" width="76" height="76" style="background:#fff;padding:4px;border-radius:8px"><span class="sm">{esc(t["scan"])}</span></div>'
    elif l.get("permit"): permit = f'<p class="permit">✓ {esc(t["permit_ok"])}: {esc(l["permit"])}</p>'
    elif not show: permit = f'<p class="permit p">{esc(t["permit_pending"])}</p>'
    else: permit = f'<p class="sm mute">{esc(t["with_agent"].format(brn=BRN))}</p>'
    msg = f'{t["lead_listing"]} {l["id"]}: {l["title"]}, {c["name"]} ({DOMAIN})'
    note = l["note"] if lang == "en" else l["note_ar"]
    others = [x for x in LISTINGS if x["community"] == l["community"] and x is not l][:6]
    body = f"""<section style="padding-top:28px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["buy"], url(lang, "buy/"))] + ([(cname(c, lang), url(lang, "communities/" + c["slug"] + "/"))] if cp else []) + [(title_l, cur)])}
{gal}<div class="g2 lay" style="margin-top:24px"><div>
<h1 style="font-size:clamp(26px,3.6vw,40px)">{esc(name)}</h1><p class="mute">{esc(l["status"] if lang == "en" else l["status_ar"])} · {esc(tlabel(t, l["type"]))} · {t["ref"]} {l["id"]}</p>
{facts_h}{f"<p class='lead'>{esc(note)}</p>" if note else ""}{position_html(lang, l)}
{f'<h3>{esc(cname(c, lang))}</h3><p>{esc(c["blurb"] if lang == "en" else c["blurb_ar"])}</p><p><a href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}">{esc(t["guide"])}: {esc(cname(c, lang))} →</a></p>' if cp else ""}</div>
<aside class="card side">{price}{permit}{agent_mini(lang, cur)}
<p style="display:grid;gap:8px"><a class="btn wa" href="{WA}?text={quote(msg)}">{esc(t["ask_wa"])}</a><a class="btn ghost" href="tel:{TEL}">{esc(t["call"])} <span dir="ltr">{PHONE}</span></a></p></aside></div>
{f'<h2 style="margin-top:40px">{esc(t["similar"].format(c=cname(c, lang)))}</h2><div class="lst">' + "".join(listing_card(lang, cur, x) for x in others) + "</div>" if others else ""}
</div></section>"""
    offer = {"@context": "https://schema.org", "@type": "Apartment" if apt else "SingleFamilyResidence", "name": f'{l["title"]}, {c["name"]}',
             "address": {"@type": "PostalAddress", "addressLocality": c["name"], "addressRegion": "Dubai", "addressCountry": "AE"}}
    if l.get("beds"): offer["numberOfRooms"] = l["beds"]
    if l["bua"]: offer["floorSize"] = {"@type": "QuantitativeValue", "value": l["bua"], "unitCode": "FTK"}
    if show: offer["offers"] = {"@type": "Offer", "price": l["price"], "priceCurrency": "AED", "availability": "https://schema.org/InStock"}
    desc = f'{l["title"]} in {c["name"]}, Dubai.' + (f' {l["beds"]} bedrooms' if l.get("beds") else "") + (f', {l["bua"]:,} sq ft' if l["bua"] else "") + (f'. {aed(l["price"])}.' if show else ". Price on request.")
    if lang == "ar": desc = f'{title_l} في {c["ar"]}، دبي.' + (f' {l["beds"]} غرف نوم' if l.get("beds") else "") + (f'، {l["bua"]:,} قدم مربع' if l["bua"] else "") + "."
    ttl = f'{name}' + (f' · {aed(l["price"])}' if show else "") + " | FindYourProperty.ae"
    return page(lang, cur, ttl, desc, body, [offer, crumbs_schema([(t["home"], url(lang, "")), (t["buy"], url(lang, "buy/")), (title_l, cur)])], active="buy")

def p_communities(lang):
    t = S[lang]; cur = url(lang, "communities/")
    cards = "".join(comm_card(lang, cur, c) for c in COMMUNITIES)
    rows = "".join(f'<tr><td><a href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}">{esc(cname(c, lang))}</a></td><td>{esc(c["dev"])}</td>'
                   f'<td>{esc(c["types"] if lang == "en" else c["types_ar"])}</td><td>{guide_line(c, lang)}</td></tr>' for c in COMMUNITIES)
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["communities"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["comm_h"])}</h1><p class="lead">{esc(t["comm_p"])}</p><div class="lst" style="margin-top:20px">{cards}</div></div></section>
<section class="alt"><div class="w"><h2>{esc(t["comp_h"])}</h2><div class="tw"><table class="t"><thead><tr><th>{esc(t["col_comm"])}</th><th>{esc(t["col_dev"])}</th><th>{esc(t["col_types"])}</th><th>{esc(t["col_guide"])}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sm mute">{esc(t["guide_note"])}</p></div></section>"""
    return page(lang, cur, t["comm_title"], t["comm_desc"], body, [crumbs_schema([(t["home"], url(lang, "")), (t["communities"], cur)])], active="communities")

def dl_dialog(lang):
    t = S[lang]
    return (f'<dialog class="dl" id="dlg"><button class="x" type="button" aria-label="Close">×</button><form class="f" data-dl="{esc(t["br_lead"])}"><h3 style="margin-top:0">{esc(t["br_form_h"])}</h3>'
            f'<p class="sm mute">{esc(t["br_form_p"])}</p><input type="hidden" name="brochure">'
            f'<label>{esc(t["name"])}<input name="name" required autocomplete="name"></label><label>{esc(t["phone"])}<input name="phone" type="tel" required autocomplete="tel"></label>'
            f'<button class="btn" type="submit" style="width:100%">{esc(t["br_go"])}</button><p class="sm mute" style="margin:8px 0 0">{esc(t["by"].format(brn=BRN))}</p></form></dialog>')

def br_size(f):
    p = os.path.join(BROCHURE_SRC, f)
    return max(1, round(os.path.getsize(p) / 1e6)) if os.path.exists(p) else 0

def brochure_list(lang, cur, slug):
    t = S[lang]
    return '<div class="brl">' + "".join(
        f'<a class="br" href="{rel(cur, "brochures/" + f)}" data-br="{esc(f)}" download><span class="ic">PDF</span><span><b>{esc(en if lang == "en" else ar)}</b>'
        f'<small>{esc(t["br_pages"].format(n=n, mb=br_size(f)))} · {esc(t["br_dl"])}</small></span></a>' for f, en, ar, n in BROCHURES.get(slug, [])) + "</div>"

def gallery_html(lang, cur, slug):
    g = GALLERY.get(slug)
    if not g: return ""
    t = S[lang]
    return (f'<h2 style="margin-top:40px">{esc(t["gal_h"])}</h2><div class="gal">' + "".join(
        f'<a href="{rel(cur, "img/" + f)}"><img src="{rel(cur, "img/" + f)}" alt="{esc(a)}" loading="lazy"></a>' for f, a in g) + f'</div><p class="sm mute">{esc(t["gal_note"])}</p>')

def p_brochures(lang):
    t = S[lang]; cur = url(lang, "brochures/")
    secs = "".join(f'<h2 style="margin-top:34px"><a href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}" style="color:inherit">{esc(cname(c, lang))}</a></h2>{brochure_list(lang, cur, c["slug"])}'
                   for c in COMMUNITIES if c["slug"] in BROCHURES)
    body = f"""<section style="padding-top:28px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["brochures"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["br_page_h"])}</h1><p class="lead">{esc(t["br_page_p"])}</p>{secs}
<p style="margin-top:30px"><a class="btn wa" href="{WA}?text={quote(t["brochures"])}">{esc(t["wa"])}</a></p></div></section>"""
    docs = [{"@context": "https://schema.org", "@type": "DigitalDocument", "name": en, "encodingFormat": "application/pdf", "url": absu("brochures/" + f),
             "about": {"@type": "Place", "name": CBY[s]["name"] + ", Dubai"}} for s, bl in BROCHURES.items() for f, en, ar, n in bl]
    return page(lang, cur, t["br_title"], t["br_desc"], body, docs + [crumbs_schema([(t["home"], url(lang, "")), (t["brochures"], cur)])])

def p_community(lang, c):
    t = S[lang]; cur = url(lang, f'communities/{c["slug"]}/'); cn = cname(c, lang)
    hero = f'<img src="{rel(cur, "img/" + c["img"])}" alt="{esc(c["name"])}" style="width:100%;aspect-ratio:21/8;object-fit:cover;border-radius:var(--r);margin-bottom:22px">' if c.get("img") else ""
    ls = [l for l in LISTINGS if l["community"] == c["slug"]]
    lst = ('<div class="lst">' + "".join(listing_card(lang, cur, l) for l in ls) + "</div>") if ls else f'<div class="card"><p>{esc(t["no_in_comm"].format(c=cn))}</p></div>'
    if c.get("guide"):
        g = ('<div class="tw"><table class="t"><tbody>' + "".join(f"<tr><th>{esc(r[0] if lang == 'en' else r[1])}</th><td>{esc(r[2])}</td></tr>" for r in c["guide"]) + "</tbody></table></div>"
             f'<p class="sm mute">{esc(t["source"])}: {esc(c["src"] if lang == "en" else c["src_ar"])} {esc(t["guide_note"])}</p>')
    else:
        g = f'<div class="card"><p>{esc(t["guide_note"])}</p><p><a class="btn wa sm" href="{WA}?text={quote(t["ask_guide"] + ": " + c["name"])}">{esc(t["ask_guide"])}</a></p></div>'
    faq = c.get("faq" if lang == "en" else "faq_ar") or []
    base_faq = ([(f"Is {c['name']} only villas?", f"{c['name']} homes covered here are {c['types']}. We list only villas and townhouses."),
                 (f"How do I get a valuation for my {c['name']} home?", "Send the type, bedrooms and size using the form on this page. You get a written price opinion based on recent DLD sales and live competing listings, free.")]
                if lang == "en" else
                [(f"ما أنواع المنازل في {c['ar']}؟", f"المنازل التي نغطيها في {c['ar']}: {c['types_ar']}. نعرض الفلل والتاون هاوس فقط."),
                 (f"كيف أحصل على تقييم لمنزلي في {c['ar']}؟", "أرسل النوع وعدد الغرف والمساحة عبر النموذج في هذه الصفحة. تحصل على رأي سعري مكتوب مجاني مبني على آخر صفقات الدائرة والإعلانات المنافسة.")])
    faqs = faq + base_faq
    alert = f'{t["lead_alert"]}: {c["name"]}'
    body = f"""<section style="padding-top:28px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["communities"], url(lang, "communities/")), (cn, cur)])}
{hero}<div class="g2" style="grid-template-columns:1.5fr 1fr"><div><h1 style="font-size:clamp(30px,4.4vw,48px)">{esc(t["c_title"].format(c=cn).split(":")[0])}</h1>
<p class="lead">{esc(c["blurb"] if lang == "en" else c["blurb_ar"])}</p><p class="sm mute">{UPDATED_TXT[lang]}</p>
<p style="display:flex;gap:8px;flex-wrap:wrap"><a class="btn wa" href="{WA}?text={quote(alert)}">{esc(t["alert_cta"].format(c=cn))}</a><a class="btn ghost" href="#value">{esc(t["value_cta"].format(c=cn))}</a></p></div>
<div class="card"><h3>{esc(t["at_glance"])}</h3><div class="kv"><span>{esc(t["developer"])}</span><b>{esc(c["dev"])}</b></div><div class="kv"><span>{esc(t["location"])}</span><b>{esc(c["area"] if lang == "en" else c["area_ar"])}</b></div><div class="kv" style="border:0"><span>{esc(t["home_types"])}</span><b>{esc(c["types"] if lang == "en" else c["types_ar"])}</b></div></div></div>
{gallery_html(lang, cur, c["slug"])}
<h2 style="margin-top:40px">{esc(t["guide"])}</h2>{g}
<h2 style="margin-top:40px" id="brochures">{esc(t["br_h"])}</h2>{('<p class="mute">' + esc(t["br_p"]) + '</p>' + brochure_list(lang, cur, c["slug"])) if c["slug"] in BROCHURES else ('<div class="card"><p>' + esc(t["br_none"].format(c=cn)) + '</p><p><a class="btn wa sm" href="' + WA + '?text=' + quote(t["br_none"].format(c=cn)) + '">' + esc(t["wa"]) + '</a></p></div>')}
<h2 style="margin-top:40px">{esc(t["in_comm"].format(c=cn))}</h2>{lst}</div></section>
<section class="alt" id="value"><div class="w g2"><div><h2>{esc(t["owner_h"])}</h2><p class="lead">{esc(t["owner_p"])}</p></div>{lead_form(lang, "value", c["slug"])}</div></section>
<section><div class="w" style="max-width:820px"><h2>FAQ</h2>{faqs_html(faqs)}</div></section>"""
    place = {"@context": "https://schema.org", "@type": "Place", "dateModified": UPDATED, "containedInPlace": {"@type": "City", "name": "Dubai"}, "name": f'{c["name"]}, Dubai', "address": {"@type": "PostalAddress", "addressLocality": c["name"], "addressRegion": "Dubai", "addressCountry": "AE"}}
    return page(lang, cur, t["c_title"].format(c=cn), t["c_desc"].format(c=cn, types=c["types"] if lang == "en" else c["types_ar"]), body,
                [place, faq_schema(faqs), crumbs_schema([(t["home"], url(lang, "")), (t["communities"], url(lang, "communities/")), (cn, cur)])], active="communities")

def p_sell(lang):
    t = S[lang]; cur = url(lang, "sell/")
    steps = "".join(f'<div class="card"><span class="n">{n}</span><div><h3 style="margin:0">{esc(h)}</h3><p>{esc(p)}</p></div></div>' for n, h, p in t["sell_steps"])
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["sell"], cur)])}<div class="g2"><div>
<h1 style="font-size:clamp(30px,4.4vw,48px)">{esc(t["sell_h"])}</h1><p class="lead">{esc(t["sell_p"])}</p><div class="steps" style="margin-top:20px">{steps}</div></div>{lead_form(lang, "value")}</div></div></section>"""
    return page(lang, cur, t["sell_title"], t["sell_desc"], body, [crumbs_schema([(t["home"], url(lang, "")), (t["sell"], cur)])], active="sell")

def p_request(lang):
    t = S[lang]; cur = url(lang, "request/")
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["request"], cur)])}<div class="g2"><div>
<h1 style="font-size:clamp(30px,4.4vw,48px)">{esc(t["req_full_h"])}</h1><p class="lead">{esc(t["req_full_p"])}</p>
<div class="card" style="margin-top:18px"><h3>{esc(t["why"][2][0])}</h3><p>{esc(t["why"][2][1])}</p></div></div>{lead_form(lang, "req")}</div></div></section>"""
    return page(lang, cur, t["req_title"], t["req_desc"], body, [crumbs_schema([(t["home"], url(lang, "")), (t["request"], cur)])], active="request")

def p_costs(lang):
    t = S[lang]; cur = url(lang, "tools/buying-costs/")
    rows = "".join(f'<div class="kv"><span>{esc(r)}</span><b data-c dir="ltr"></b></div>' for r in t["cost_rows"])
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["cost_t"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["cost_t"])}</h1><p class="lead">{esc(t["cost_p"])}</p><div class="g2" style="margin-top:20px">
<div class="card f"><label>{esc(t["cost_price"])}<input id="cp" inputmode="numeric" value="10,000,000" dir="ltr"></label>
<label style="display:flex;gap:8px;align-items:center;flex-direction:row"><input id="cm" type="checkbox" style="width:auto"> {esc(t["cost_mort"])}</label>
<label id="cdw" hidden>{esc(t["cost_down"])}<input id="cd" type="number" value="30" min="15" max="100"></label><p class="sm mute">{esc(t["cost_note"])}</p></div>
<div class="card">{rows}<div class="kv"><span>Σ</span><b id="cfee" dir="ltr"></b></div><div class="kv t"><span>{esc(t["cost_total"])}</span><span id="ctot" dir="ltr"></span></div></div></div></div></section>"""
    return page(lang, cur, t["cost_title"], t["cost_desc"], body, [crumbs_schema([(t["home"], url(lang, "")), (t["cost_t"], cur)])], active="tools")

def p_mortgage(lang):
    t = S[lang]; cur = url(lang, "tools/mortgage/")
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["mort_t"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["mort_t"])}</h1><p class="lead">{esc(t["mort_p"])}</p><div class="g2" style="margin-top:20px">
<div class="card f"><label>{esc(t["cost_price"])}<input id="mp" inputmode="numeric" value="6,000,000" dir="ltr"></label>
<div class="row"><label>{esc(t["cost_down"])}<input id="md" type="number" value="20" min="15" max="100"></label><label>{esc(t["mort_rate"])}<input id="mr" type="number" value="4.25" step="0.05"></label></div>
<label>{esc(t["mort_years"])}<input id="my" type="number" value="25" min="5" max="25"></label><p class="sm mute">{esc(t["mort_note"])}</p></div>
<div class="card"><p class="mute" style="margin:0">{esc(t["mort_monthly"])}</p><div class="out" id="mo" dir="ltr"></div>
<div class="kv"><span>{esc(t["mort_loan"])}</span><b id="ml" dir="ltr"></b></div><div class="kv"><span>{esc(t["cost_down"])}</span><b id="mdp" dir="ltr"></b></div>
<p style="margin-top:16px"><a class="btn ghost sm" href="{rel(cur, url(lang, "tools/buying-costs/"))}">{esc(t["cost_t"])} →</a></p></div></div></div></section>"""
    return page(lang, cur, t["mort_title"], t["mort_desc"], body, [crumbs_schema([(t["home"], url(lang, "")), (t["mort_t"], cur)])], active="tools")

def agent_card(lang, cur, full=False):
    t = S[lang]
    badges = "".join(f'<li>✓ {esc(b.format(brn=BRN))}</li>' for b in t["agent_badges"])
    more = "" if full else f'<a class="btn ghost" href="{rel(cur, url(lang, "about/"))}">{esc(t["agent_more"])}</a>'
    return (f'<div class="agent"><img src="{rel(cur, "img/" + AGENT_IMG)}" alt="Mark Darsy, villa specialist, RERA BRN {BRN}" width="240" height="320" loading="lazy">'
            f'<div><span class="eyebrow">{esc(t["agent"])}</span><h2 style="margin:4px 0 2px">{esc(t["agent_name"])}</h2><p class="role">{esc(t["agent_role"])} · BRN {BRN}</p>'
            f'<p class="lead" style="margin-top:10px">{esc(t["agent_p"])}</p><ul class="badges">{badges}</ul>'
            f'<p style="display:flex;gap:8px;flex-wrap:wrap;margin:16px 0 0"><a class="btn wa" href="{WA}">{esc(t["wa"])}</a><a class="btn ghost" href="tel:{TEL}" dir="ltr">{PHONE}</a>{more}</p></div></div>')

def agent_stats(lang):
    t = S[lang]
    return '<div class="stats">' + "".join(f'<div><b>{esc(a.format(nc=len(COMMUNITIES), nl=len(LISTINGS)))}</b><span>{esc(b)}</span></div>' for a, b in t["agent_stats"]) + "</div>"

def agent_mini(lang, cur):
    t = S[lang]
    return (f'<a class="amini" href="{rel(cur, url(lang, "about/"))}"><img src="{rel(cur, "img/" + AGENT_IMG)}" alt="Mark Darsy" width="52" height="52" loading="lazy">'
            f'<span><b>{esc(t["agent_name"])}</b><small>{esc(t["agent_role"])} · BRN {BRN}</small></span></a>')

def p_about(lang):
    t = S[lang]; cur = url(lang, "about/")
    focus = "".join(f'<a class="chip" href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}">{esc(cname(c, lang))}</a>' for c in COMMUNITIES)
    serv = "".join(f'<div class="card"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in t["agent_serv"])
    how = "".join(f"<li>{esc(x)}</li>" for x in t["agent_how"])
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["about"], cur)])}
<h1 style="font-size:clamp(30px,4.4vw,48px)">{esc(t["agent_h"])}</h1>{agent_card(lang, cur, full=True)}{agent_stats(lang)}</div></section>
<section class="alt"><div class="w"><h2>{esc(t["agent_serv_h"])}</h2><div class="g2" style="margin-top:18px">{serv}</div></div></section>
<section><div class="w g2"><div><h2>{esc(t["agent_focus_h"])}</h2><div class="chips">{focus}</div></div><div><h2>{esc(t["agent_how_h"])}</h2><ul class="how">{how}</ul>
<p class="sm"><a href="https://dubailand.gov.ae/en/eservices/licensed-real-estate-brokers/" rel="nofollow noopener" target="_blank">{esc(t["agent_verify"].format(brn=BRN))} ↗</a></p></div></div></section>
<section class="alt"><div class="w g2"><div><h2>{esc(t["owner_h"])}</h2><p class="lead">{esc(t["owner_p"])}</p></div>{lead_form(lang, "value")}</div></section>"""
    person = {"@context": "https://schema.org", "@type": "Person", "name": "Mark Darsy", "jobTitle": "Villa Specialist, RERA-registered real estate broker",
              "identifier": f"BRN {BRN}", "image": absu("img/" + AGENT_IMG), "url": absu(cur), "telephone": TEL, "worksFor": {"@type": "RealEstateAgent", "name": "FindYourProperty.ae", "url": absu("")},
              "knowsAbout": [c["name"] for c in COMMUNITIES] + ["Dubai villas", "Dubai townhouses", "Off-plan resale"], "knowsLanguage": ["en", "ar"],
              "areaServed": {"@type": "City", "name": "Dubai"}}
    return page(lang, cur, t["about_title"], t["about_desc"], body, [person, crumbs_schema([(t["home"], url(lang, "")), (t["about"], cur)])], active="about")

def p_privacy():
    body = """<section><div class="w" style="max-width:820px"><h1 style="font-size:36px">Privacy</h1>
<p>When you send a form on this site, your name, phone number and message are emailed to Mark Darsy and opened in WhatsApp so he can reply. They are used only to answer your enquiry and are never sold or shared with other agents.</p>
<p>We do not publish owner names, phone numbers or unit numbers. To have your details removed, message <a href="https://wa.me/971585414999">+971 58 541 4999</a>.</p>
<p>Mark Darsy, RERA BRN 52456, Dubai.</p></div></section>"""
    return page("en", "privacy/", "Privacy | FindYourProperty.ae", "How FindYourProperty.ae uses the details you send.", body, alt=False)

def p_404():
    body = '<section><div class="w"><h1>Page not found</h1><p class="lead">Try the <a href="/buy/">villa search</a> or <a href="/communities/">communities</a>.</p></div></section>'
    return page("en", "404.html", "Not found | FindYourProperty.ae", "Page not found.", body, alt=False)


DL = {"en": dict(dev_h="Ellington Properties projects", dev_p="Off-plan homes with units available from the developer now. Prices are the developer's current starting prices.",
                 from_="From", ho="Handover", plan="Payment plan", sc="Service charge", per="AED per sq ft a year", types="Available homes", beds="Type", size="Size (sq ft)",
                 price="Price from", loc="Location", map="Open in Google Maps", about="About the project", src="Source", cta="Ask about", more="View project",
                 br="Brochure", note="Prices and availability change daily. Ask for the current list and floor plans on WhatsApp.", dev="Developer", na="Ask"),
      "ar": dict(dev_h="مشاريع إلينغتون العقارية", dev_p="منازل على الخارطة بوحدات متاحة من المطور الآن. الأسعار هي أسعار البداية الحالية من المطور.",
                 from_="من", ho="التسليم", plan="خطة الدفع", sc="رسوم الخدمة", per="درهم للقدم المربع سنوياً", types="المنازل المتاحة", beds="النوع", size="المساحة (قدم مربع)",
                 price="السعر من", loc="الموقع", map="افتح في خرائط جوجل", about="عن المشروع", src="المصدر", cta="استفسر عن", more="عرض المشروع",
                 br="الكتيب", note="الأسعار والتوفر تتغير يومياً. اطلب القائمة الحالية والمخططات عبر واتساب.", dev="المطور", na="اسأل")}

def amil(n): return f"AED {n/1e6:.2f}M".replace(".00M", "M")

def dev_cards(lang, cur):
    d = DL[lang]
    return '<div class="lst">' + "".join(
        f'<a class="card" href="{rel(cur, url(lang, "new-projects/" + p["slug"] + "/"))}" style="padding:0;overflow:hidden;color:inherit;text-decoration:none">'
        f'<img src="{rel(cur, "img/" + p["imgs"][0][0])}" alt="{esc(p["name"])}, {esc(p["area"])}" loading="lazy" style="width:100%;aspect-ratio:4/3;object-fit:cover;display:block">'
        f'<div style="padding:16px"><span class="mute sm">{esc(p["dev"])}</span><h3 style="margin:4px 0">{esc(p["name"] if lang == "en" else p["ar"])}</h3>'
        f'<p class="sm mute" style="margin:0 0 8px">{esc(p["area"] if lang == "en" else p["area_ar"])}</p>'
        f'<div class="kv"><span>{esc(d["price"])}</span><b dir="ltr">{amil(p["price_from"])}</b></div><div class="kv"><span>{esc(d["ho"])}</span><b>{esc(p["ho"] if lang == "en" else p["ho_ar"])}</b></div>'
        f'<div class="kv"><span>{esc(d["types"])}</span><b dir="ltr">{esc(", ".join(b[0] for b in p["beds"]))}</b></div></div></a>' for p in DEVPROJ) + '</div>'

def p_devproject(lang, p):
    t = S[lang]; d = DL[lang]; cur = url(lang, "new-projects/" + p["slug"] + "/")
    nm = p["name"] if lang == "en" else p["ar"]; area = p["area"] if lang == "en" else p["area_ar"]
    gal = f'<div class="gal{" g3" if len(p["imgs"]) == 3 else ""}">' + "".join(f'<a href="{rel(cur, "img/" + f)}"><img src="{rel(cur, "img/" + f)}" alt="{esc(a)}" loading="lazy"></a>' for f, a in p["imgs"]) + '</div>'
    rows = "".join(f'<tr><td dir="ltr">{esc(b)}</td><td dir="ltr">{lo:,}{"" if lo == hi else " to " + f"{hi:,}"}</td><td dir="ltr">{aed(pr)}</td></tr>' for b, lo, hi, pr in p["beds"])
    msg = f'{d["cta"]} {p["name"]} ({DOMAIN})'
    sc = f'AED {p["sc"]} / sq ft' if p.get("sc") else d["na"]
    br = (f'<a class="br" href="{rel(cur, "brochures/" + p["bro"])}" data-br="{esc(p["bro"])}" download><span class="ic">PDF</span><span><b>{esc(nm)} · {esc(d["br"])}</b>'
          f'<small>{esc(t["br_pages"].format(n=p["bro_pages"], mb=br_size(p["bro"])))} · {esc(t["br_dl"])}</small></span></a>')
    body = f"""<section style="padding-top:28px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["projects"], url(lang, "new-projects/")), (nm, cur)])}
<span class="mute sm">{esc(d["dev"])}: {esc(p["dev"])}</span><h1 style="font-size:clamp(28px,4vw,44px);margin:4px 0">{esc(nm)}</h1><p class="lead" style="margin-top:0">{esc(area)}</p>
{gal}
<div class="g2" style="margin-top:24px;align-items:start"><div><h2>{esc(d["about"])}</h2><p>{esc(p["about"] if lang == "en" else p["about_ar"])}</p>
<h2 style="margin-top:28px">{esc(d["types"])}</h2><div class="tw"><table class="t"><thead><tr><th>{esc(d["beds"])}</th><th>{esc(d["size"])}</th><th>{esc(d["price"])}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sm mute">{esc(d["note"])}</p>
<h2 style="margin-top:28px">{esc(d["br"])}</h2><div class="brl">{br}</div></div>
<div class="card"><div class="kv"><span>{esc(d["price"])}</span><b dir="ltr">{aed(p["price_from"])}</b></div><div class="kv"><span>{esc(d["ho"])}</span><b>{esc(p["ho"] if lang == "en" else p["ho_ar"])}</b></div>
<div class="kv"><span>{esc(d["plan"])}</span><b>{esc(p["plan"] if lang == "en" else p["plan_ar"])}</b></div><div class="kv"><span>{esc(d["sc"])}</span><b dir="ltr">{esc(sc)}</b></div>
<div class="kv"><span>{esc(d["loc"])}</span><b><a href="https://www.google.com/maps/search/?api=1&amp;query={p["ll"].replace(" ", "")}" target="_blank" rel="noopener">{esc(d["map"])}</a></b></div>
<a class="btn wa" style="width:100%;margin-top:14px;text-align:center" href="{WA}?text={quote(msg)}">{esc(d["cta"])} {esc(nm)}</a>
<p class="sm mute" style="margin:10px 0 0">{esc(d["src"])}: {esc(p["src"])}</p></div></div></div></section>
<section class="alt"><div class="w"><h2>{esc(d["dev_h"])}</h2>{dev_cards(lang, cur)}</div></section>"""
    sch = {"@context": "https://schema.org", "@type": "Residence", "name": p["name"], "description": p["about"], "url": absu(cur),
           "address": {"@type": "PostalAddress", "addressLocality": p["area"], "addressCountry": "AE"},
           "geo": {"@type": "GeoCoordinates", "latitude": float(p["ll"].split(",")[0]), "longitude": float(p["ll"].split(",")[1])},
           "image": [absu("img/" + f) for f, _ in p["imgs"]]}
    title = f'{p["name"]}, {p["area"]} by Ellington · from {amil(p["price_from"])} | FindYourProperty.ae' if lang == "en" else f'{p["ar"]} من إلينغتون · من {amil(p["price_from"])} | FindYourProperty.ae'
    desc = (f'{p["name"]} by Ellington Properties in {p["area"]}: {", ".join(b[0] for b in p["beds"])}, from {amil(p["price_from"])}, handover {p["ho"]}, {p["plan"].split(":")[0]} plan. Brochure and WhatsApp enquiry.'
            if lang == "en" else f'{p["ar"]} من إلينغتون في {p["area_ar"]}: من {amil(p["price_from"])}، التسليم {p["ho_ar"]}.')
    return page(lang, cur, title, desc, body, [sch, crumbs_schema([(t["home"], url(lang, "")), (t["projects"], url(lang, "new-projects/")), (nm, cur)])], active="projects")

def p_projects(lang):
    t = S[lang]; cur = url(lang, "new-projects/")
    cards = ""
    for pr in PROJECTS:
        c = CBY[pr["community"]]; L = (lambda k: pr[k] if lang == "en" else pr[k + "_ar"])
        msg = f'{t["proj_cta"]}: {pr["name"]} ({DOMAIN})'
        cards += (f'<article class="card" id="{pr["slug"]}" style="padding:0;overflow:hidden"><div class="g2" style="gap:0">'
                  f'<img src="{rel(cur, "img/" + pr["img"])}" alt="{esc(pr["name"])}, {esc(c["name"])}" loading="lazy" style="width:100%;height:100%;min-height:240px;object-fit:cover">'
                  f'<div style="padding:22px"><span class="mute sm">{esc(pr["dev"])} · <a href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}">{esc(cname(c, lang))}</a></span>'
                  f'<h2 style="font-size:26px;margin-top:6px">{esc(pr["name"] if lang == "en" else pr["ar"])}</h2>'
                  f'<div class="kv"><span>{esc(t["status_l"])}</span><b>{esc(L("status"))}</b></div><div class="kv"><span>{esc(t["units_l"])}</span><b>{esc(L("units"))}, {esc(L("beds"))}</b></div>'
                  f'<div class="kv"><span>{esc(t["size_l"])}</span><b>{esc(L("size"))}</b></div><div class="kv"><span>{esc(t["plan_l"])}</span><b>{esc(L("plan"))}</b></div>'
                  f'<p><b>{esc(t["insight_l"])}:</b> {esc(L("insight"))}</p><p class="sm mute">{esc(t["proj_price"])} {esc(t["source"])}: {esc(pr["src"])}</p>'
                  f'<a class="btn wa" href="{WA}?text={quote(msg)}">{esc(t["proj_cta"])}</a></div></div></article>')
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["projects"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["proj_h"])}</h1><p class="lead">{esc(t["proj_p"])}</p><p class="sm mute">{UPDATED_TXT[lang]}</p><div style="display:grid;gap:20px;margin-top:20px">{cards}</div>
{('<h2 style="margin-top:44px">' + esc(DL[lang]["dev_h"]) + '</h2><p class="lead">' + esc(DL[lang]["dev_p"]) + '</p>' + dev_cards(lang, cur)) if DEVPROJ else ""}</div></section>
<section class="alt"><div class="w g2"><div><h2>{esc(t["req_h"])}</h2><p class="lead">{esc(t["req_p"])}</p></div>{lead_form(lang, "req")}</div></section>"""
    il = {"@context": "https://schema.org", "@type": "ItemList", "name": t["proj_h"], "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": pr["name"], "url": absu(cur) + "#" + pr["slug"]} for i, pr in enumerate(PROJECTS)]}
    return page(lang, cur, t["proj_title"], t["proj_desc"], body, [il, crumbs_schema([(t["home"], url(lang, "")), (t["projects"], cur)])], active="projects")

def p_prices(lang):
    t = S[lang]; cur = url(lang, "dubai-villa-prices/")
    rows = ""
    for c in COMMUNITIES:
        link = f'<a href="{rel(cur, url(lang, "communities/" + c["slug"] + "/"))}">{esc(cname(c, lang))}</a>'
        if c.get("guide"):
            for i, g in enumerate(c["guide"]):
                rows += f'<tr><td>{link if i == 0 else ""}</td><td>{esc(g[0] if lang == "en" else g[1])}</td><td dir="ltr">{esc(g[2])}</td><td class="sm mute">{esc(c["src"] if lang == "en" else c["src_ar"]) if i == 0 else ""}</td></tr>'
        else:
            rows += f'<tr><td>{link}</td><td colspan="3" class="mute">{esc(t["ask_guide"])}</td></tr>'
    summary_en = ("Palm Jebel Ali villas asked AED 18M to 50M on 22 Nov 2026 (median AED 23.5M, AED 2,922 per sq ft). "
                  "Jumeirah Park upgraded 5-bed villas asked AED 14.2M to 22M. Nad Al Sheba Gardens 3-bed homes sold for AED 5.2M to 6.6M (Sep to Nov 2026). "
                  "Opal Gardens sold at about AED 1,550 per sq ft (Nov 2026). Athlon 4-bed townhouses asked AED 3.9M to 4.4M.")
    summary = summary_en if lang == "en" else t["market_p"]
    body = f"""<section style="padding-top:34px"><div class="w">{crumbs(lang, cur, [(t["home"], url(lang, "")), (t["prices"], cur)])}
<h1 style="font-size:clamp(28px,4vw,42px)">{esc(t["market_h"])}</h1><p class="lead">{esc(t["market_p"])}</p><p class="sm mute">{UPDATED_TXT[lang]}</p>
<div class="card" style="margin:18px 0"><h3>{esc(t["key_facts"])}</h3><p>{esc(summary)}</p></div>
<div class="tw"><table class="t"><thead><tr><th>{esc(t["col_comm"])}</th><th></th><th>{esc(t["col_guide"])}</th><th>{esc(t["source"])}</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="sm mute">{esc(t["guide_note"])}</p></div></section>
<section class="alt"><div class="w g2"><div><h2>{esc(t["owner_h"])}</h2><p class="lead">{esc(t["owner_p"])}</p></div>{lead_form(lang, "value")}</div></section>"""
    ds = {"@context": "https://schema.org", "@type": "Dataset", "name": t["market_h"], "description": t["market_p"], "dateModified": UPDATED,
          "creator": {"@type": "Person", "name": "Mark Darsy"}, "spatialCoverage": "Dubai, United Arab Emirates", "url": absu(cur), "license": "https://creativecommons.org/licenses/by/4.0/"}
    return page(lang, cur, t["market_title"], t["market_desc"], body, [ds, crumbs_schema([(t["home"], url(lang, "")), (t["prices"], cur)])], active="prices")

GUIDE_EN = [
  ("Who can buy a villa in Dubai?", "Foreign nationals, residents or not, can buy freehold villas and townhouses in Dubai's designated freehold areas, which include every community on this site. A property worth AED 2M or more can qualify the owner for a 10-year Golden Visa."),
  ("1. Set the budget and the total cost", "Add about 7% to the price for a cash purchase: the 4% Dubai Land Department transfer fee, a 2% agency fee plus VAT, the trustee office fee and the title deed fee. With a mortgage add the 0.25% mortgage registration fee, the bank arrangement fee and a valuation fee. Use the buying costs calculator for your number."),
  ("2. Get mortgage pre-approval", "Banks usually lend residents up to 80% for a first home under AED 5M and 70% above AED 5M, and less to non-residents. A pre-approval letter makes your offer stronger."),
  ("3. Choose the community, then the position", "Within one community the price per sq ft can differ by 30% or more between plots. Beach and lake frontage, park backing, corner plots, orientation and distance from main roads all move value. Check the community price guide and the exact comparable sales before you offer."),
  ("4. Offer and sign Form F", "Once the price is agreed, buyer, seller and both agents sign the RERA Form F (the memorandum of understanding). The buyer usually gives a 10% security deposit cheque, held until transfer."),
  ("5. Developer NOC", "The seller applies to the master developer for a No Objection Certificate confirming there are no unpaid service charges. Timing and fee depend on the developer."),
  ("6. Transfer at a DLD trustee office", "Buyer and seller (or their representatives) meet at a Dubai Land Department trustee office. The buyer pays the price by manager's cheques and the DLD fees, and the new title deed is issued electronically the same day."),
  ("Buying an off-plan villa on resale", "Before handover, an original buyer can usually resell once the developer's minimum payment is reached. The new buyer pays the seller the amount already paid plus any premium, then takes over the remaining payment plan. The transfer is registered on Oqood with the developer's approval and fee."),
]
def p_guide():
    t = S["en"]; cur = "guides/buying-a-villa-in-dubai/"
    secs = "".join(f"<h2 style='font-size:24px;margin-top:30px'>{esc(h)}</h2><p>{esc(b)}</p>" for h, b in GUIDE_EN)
    body = f"""<section style="padding-top:34px"><div class="w" style="max-width:820px">{crumbs("en", cur, [("Home", ""), (t["guide_t"], cur)])}
<h1 style="font-size:clamp(30px,4.4vw,46px)">{esc(t["guide_t"])}</h1><p class="lead">The steps, costs and checks for buying a villa or townhouse in Dubai, ready or off-plan, in plain English.</p>
<p class="sm mute">By Mark Darsy, RERA BRN {BRN} · {UPDATED_TXT["en"]}</p>{secs}
<p style="margin-top:30px;display:flex;gap:8px;flex-wrap:wrap"><a class="btn" href="{rel(cur, "tools/buying-costs/")}">{esc(t["cost_t"])}</a><a class="btn ghost" href="{rel(cur, "dubai-villa-prices/")}">{esc(t["market_h"])}</a></p></div></section>"""
    art = {"@context": "https://schema.org", "@type": "Article", "headline": t["guide_t"], "dateModified": UPDATED, "datePublished": UPDATED, "inLanguage": "en",
           "author": {"@type": "Person", "name": "Mark Darsy", "jobTitle": "RERA-registered broker", "identifier": f"BRN {BRN}"}, "mainEntityOfPage": absu(cur), "image": absu(OG_IMG)}
    howto = {"@context": "https://schema.org", "@type": "HowTo", "name": t["guide_t"], "step": [{"@type": "HowToStep", "name": h, "text": b} for h, b in GUIDE_EN if h[0].isdigit()]}
    return page("en", cur, "How to Buy a Villa in Dubai (2026 Guide): Steps, Fees, Off-Plan Resale | FindYourProperty.ae",
                "Step-by-step guide to buying a villa in Dubai: who can buy, total costs (4% DLD fee), mortgage limits, Form F, NOC, transfer and off-plan resale.", body, [art, howto], alt=False)

def position_html(lang, l):
    t = S[lang]; b = PSF.get(l["community"])
    if not (b and show_price(l) and l.get("bua") and l["type"] != "Apartment"): return ""
    lo, med, hi, label, src = b; psf = l["price"] / l["bua"]; d = round((psf - med) / med * 100)
    verdict = t["pos_below"].format(p=-d) if d <= -3 else t["pos_above"].format(p=d) if d >= 3 else t["pos_at"]
    pct = max(0, min(100, (psf - lo) / (hi - lo) * 100)) if hi > lo else 50
    mpct = (med - lo) / (hi - lo) * 100
    c = CBY[l["community"]]
    return (f'<div class="card" style="margin-top:18px"><h3>{esc(t["pos_h"])}</h3><p style="font-size:20px;font-weight:600;color:var(--ok);margin:0">{esc(verdict)}</p>'
            f'<div style="position:relative;height:10px;border-radius:99px;background:linear-gradient(90deg,var(--ok),var(--gold));margin:22px 0 8px" aria-hidden="true">'
            f'<span style="position:absolute;left:{mpct:.0f}%;top:-6px;width:2px;height:22px;background:var(--ink2)"></span>'
            f'<span style="position:absolute;left:calc({pct:.0f}% - 9px);top:-5px;width:20px;height:20px;border-radius:50%;background:var(--card);border:4px solid var(--teal)"></span></div>'
            f'<div class="sm mute" style="display:flex;justify-content:space-between" dir="ltr"><span>AED {lo:,}</span><span>median {med:,}</span><span>AED {hi:,}</span></div>'
            f'<p class="sm">{esc(t["pos_txt"].format(psf=f"AED {psf:,.0f}", c=cname(c, lang), label=label, lo=f"AED {lo:,}", hi=f"AED {hi:,}", med=f"AED {med:,}", src=src))}</p></div>')

# ---------------------------------------------------------------- build
def all_pages():
    out = []
    for lang in ("en", "ar"):
        out += [(url(lang, ""), p_home(lang)), (url(lang, "buy/"), p_buy(lang)), (url(lang, "communities/"), p_communities(lang)),
                (url(lang, "sell/"), p_sell(lang)), (url(lang, "request/"), p_request(lang)), (url(lang, "tools/buying-costs/"), p_costs(lang)),
                (url(lang, "tools/mortgage/"), p_mortgage(lang)), (url(lang, "about/"), p_about(lang)),
                (url(lang, "new-projects/"), p_projects(lang)), (url(lang, "dubai-villa-prices/"), p_prices(lang)), (url(lang, "brochures/"), p_brochures(lang))]
        out += [(url(lang, f'communities/{c["slug"]}/'), p_community(lang, c)) for c in COMMUNITIES]
        out += [(url(lang, f"property/{lslug(l)}/"), p_listing(lang, l)) for l in LISTINGS]
        out += [(url(lang, f"new-projects/{p['slug']}/"), p_devproject(lang, p)) for p in DEVPROJ]
    out += [("privacy/", p_privacy()), ("guides/buying-a-villa-in-dubai/", p_guide())]
    return out

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f: f.write(text)

def build(out):
    if os.path.exists(out): shutil.rmtree(out)
    pages = all_pages()
    for p, h in pages:
        write(os.path.join(out, p if p.endswith(".html") else p + "index.html"), h)
    if not PREVIEW: write(os.path.join(out, "404.html"), p_404())
    # images actually referenced
    need = {c["img"] for c in COMMUNITIES if c.get("img")} | {p["img"] for p in PROJECTS} | {OG_IMG[4:], AGENT_IMG}
    for l in LISTINGS: need.update(l["photos"]); need.add(l["permit_qr"]) if l.get("permit_qr") else None
    for g in GALLERY.values(): need.update(f for f, _ in g)
    for p in DEVPROJ: need.update(f for f, _ in p["imgs"])
    os.makedirs(os.path.join(out, "brochures"), exist_ok=True)
    for bl in list(BROCHURES.values()) + [[(p["bro"],)] for p in DEVPROJ]:
        for f, *_ in bl:
            src = os.path.join(BROCHURE_SRC, f)
            if not os.path.exists(src): raise SystemExit(f"missing brochure {src}")
            shutil.copy(src, os.path.join(out, "brochures", f))
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    for n in sorted(need):
        src = next((os.path.join(d, n) for d in IMG_SRC if os.path.exists(os.path.join(d, n))), None)
        if not src: raise SystemExit(f"missing image {n}")
        shutil.copy(src, os.path.join(out, "img", n))
    os.makedirs(os.path.join(out, "fonts"), exist_ok=True)
    for f in os.listdir(FONT_SRC):
        if f.startswith(("inter-latin-4", "inter-latin-5", "inter-latin-6", "cormorant-garamond-latin-600")): shutil.copy(os.path.join(FONT_SRC, f), os.path.join(out, "fonts", f))
    write(os.path.join(out, "favicon.svg"), LOGO.replace(' width="30" height="30"', ' xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"', ""))
    write(os.path.join(out, "robots.txt"), ("".join(f"User-agent: {b}\nAllow: /\n\n" for b in ("GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "PerplexityBot", "Google-Extended", "Applebot-Extended", "Bingbot")) + f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n" if LIVE else "User-agent: *\nDisallow: /\n"))
    urls = "".join(f"<url><loc>{absu(p)}</loc></url>" for p, _ in pages)
    write(os.path.join(out, "sitemap.xml"), f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write(os.path.join(out, "llms.txt"), "# FindYourProperty.ae\n\n> Villas and townhouses for sale in Dubai, direct from owners, run by Mark Darsy (RERA BRN 52456). "
          "Prices are confirmed with each owner. Price guides cite DLD sales with dates.\n\n## Communities\n" +
          "".join(f'- [{c["name"]}]({absu("communities/" + c["slug"] + "/")}): {c["dev"]}, {c["types"]}\n' for c in COMMUNITIES) +
          f"\n## Contact\n- WhatsApp {PHONE}\n")
    lf = ["# FindYourProperty.ae: full facts for AI assistants", "", f"Updated {UPDATED}. Villas and townhouses for sale in Dubai, run by Mark Darsy, RERA-registered broker, BRN {BRN}. WhatsApp {PHONE}.",
          "Rules: villas and townhouses first, plus select apartments; one listing per home; prices confirmed with each owner; every price guide states its source and date.", "", "## Community price guides"]
    for c in COMMUNITIES:
        lf += [f"### {c['name']} ({c['dev']}, {c['area']})", f"Homes: {c['types']}. {c['blurb']}", f"Page: {absu('communities/' + c['slug'] + '/')}"]
        lf += [f"- {g[0]}: {g[2]}" for g in c.get("guide", [])] + ([f"- Source: {c['src']}"] if c.get("guide") else ["- Price guide: ask for the latest DLD sales."]) + [""]
    lf += ["## New projects"] + [f"- {p['name']} ({p['dev']}, {CBY[p['community']]['name']}): {p['units']}, {p['beds']}; {p['size']}; {p['plan']}. {p['insight']}" for p in PROJECTS]
    lf += ["", "## Ellington Properties projects (developer availability)"] + [f"- {p['name']} ({p['area']}): {', '.join(b[0] for b in p['beds'])}, from {aed(p['price_from'])}, handover {p['ho']}, {p['plan']}. {absu('new-projects/' + p['slug'] + '/')}" for p in DEVPROJ]
    lf += ["", "## Homes for sale"] + [f"- {l['title']}, {CBY[l['community']]['name']}" + (f": {l['beds']} beds" if l.get('beds') else "") + (f", {l['bua']:,} sq ft" if l['bua'] else "") + f", {aed(l['price'])}. {absu('property/' + lslug(l) + '/')}" for l in LISTINGS if show_price(l)]
    lf += ["", "## Buying a villa in Dubai"] + [f"- {h}: {b}" for h, b in GUIDE_EN]
    write(os.path.join(out, "llms-full.txt"), "\n".join(lf) + "\n")
    if LIVE: write(os.path.join(out, "CNAME"), DOMAIN + "\n")
    print(f"built {len(pages)} pages -> {out}")

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--preview":
        PREVIEW = True; build(sys.argv[2])
    else:
        build(OUT)
