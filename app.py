import base64
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="AgriLab | Laboratoire d'analyses agricoles",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Font loading ----------
_FONT_PATH = Path("fonts/VIP-Rawy-Regular.otf")
_vip_rawy_b64 = ""
if _FONT_PATH.exists():
    _vip_rawy_b64 = base64.b64encode(_FONT_PATH.read_bytes()).decode("ascii")

_LANGS = {
    "Français": "fr",
    "English": "en",
    "العربية": "ar",
}

if "lang" not in st.session_state:
    st.session_state.lang = "fr"

# ---------- Translations ----------
T = {
    "fr": {
        "title": "AgriLab | Laboratoire d'analyses agricoles",
        "tagline": "Laboratoire d'analyse agricole, agro-alimentaire et environnementales",
        "nav": ["Accueil", "Services", "Notre démarche", "Contact"],
        "hero_title": "La nutrition, mais autrement",
        "hero_sub": "Confiez la gestion de vos cultures à des spécialistes — AgriLab, laboratoire des analyses agronomiques.",
        "hero_strong": "Nourrir vos cultures, c'est notre spécialité.",
        "services_intro": "Ci-dessous les services de notre laboratoire.",
        "services_title": "Nos services",
        "why_title": "Pourquoi AgriLab ?",
        "years": "Années d'expérience",
        "crops": "Cultures accompagnées",
        "reactivity": "Réactivité",
        "testimonials_title": "Ce que nos clients disent de nous",
        "partners_title": "Nos partenaires",
        "approach_title": "Notre démarche",
        "approach_intro": "Chez AgriLab, avec plus de 12 ans d'expérience, notre équipe de professionnels est parfaitement positionnée pour vous accompagner dans la réalisation réussie de vos projets agricoles. Notre engagement envers votre réussite est inébranlable.",
        "support_title": "Accompagnement par AgriLab",
        "support_text": "Nous nous engageons à aller au-delà de l'analyse en offrant une interprétation approfondie de nos résultats, que ce soit par écrit ou au travers d'un échange téléphonique personnalisé. En plus de cette interprétation, nous vous fournissons des conseils agronomiques, délivrés par un expert.",
        "purpose_title": "A quoi servent ces analyses ?",
        "purpose_items": [
            "Le diagnostic de l'origine des problèmes d'ordre nutritionnels",
            "L'économie d'engrais pour les éléments en excès",
            "La prévention des endommagements des cultures suite à des toxicités",
            "L'obtention d'un meilleur rendement et une meilleure qualité",
        ],
        "contact_title": "Entrer en contact",
        "send_title": "Envoyer un message",
        "name": "Nom",
        "email": "Email",
        "message": "Message",
        "send": "Envoyer",
        "success": "Merci ! Votre message a été envoyé (démo).",
        "more_info": "Contactez-nous pour plus d'informations et un devis personnalisé.",
        "footer_by": "Conception & réalisation par AgriLab",
        "services": [
            ("Analyse du sol", "L'analyse du sol est un outil d'aide à la décision pour adapter la fertilisation à chaque parcelle."),
            ("Analyse de l'eau d'irrigation", "La qualité de l'eau et sa composition déterminent la réussite de la fertigation."),
            ("Analyse des feuilles", "L'analyse du matériel végétal est essentielle pour suivre l'état nutritionnel des cultures."),
            ("Analyse des engrais", "Optimisez vos apports pour une fertilisation précise et économique."),
            ("Analyse des substrats", "Analyse des substrats et des fertilisants pour les cultures hors-sol."),
            ("Analyse des solutions nutritives", "Analyse des solutions nutritives, solution du sol et drainage."),
            ("Analyse des métaux lourds", "Protégez vos cultures et votre santé grâce au contrôle des métaux lourds."),
            ("Résidus", "Analyses des résidus de pesticides pour garantir la conformité de vos produits."),
            ("Environnement", "Engageons-nous pour un futur durable : sols, eaux et déchets."),
            ("Phytopathologie", "Prenez soin de vos cultures : diagnostic des maladies et ravageurs."),
            ("Microbiologie", "Analyses microbiologiques pour la sécurité alimentaire et l'hygiène."),
            ("Formation", "Formation spécialisée en fertigation et analyses agronomiques."),
            ("Pilotage de la fertigation", "Tout commence par le diagnostic pour un pilotage précis de la fertigation."),
        ],
        "testimonials": [
            ("Les analyses d'AgriLab m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger.", "Latifa Slami", "Ferme Slami"),
            ("L'investissement dans les analyses n'a jamais été une charge supplémentaire : c'est un investissement dans la précision.", "Hassan", "Gérant de ferme"),
            ("Les analyses m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger.", "Adil Benkirane", "Responsable Qualité"),
        ],
        "partners": ["ONSSA", "Domaines", "Syngenta", "Copag", "Arysta", "Canavese"],
    },
    "en": {
        "title": "AgriLab | Agricultural analysis laboratory",
        "tagline": "Agricultural, agri-food and environmental analysis laboratory",
        "nav": ["Home", "Services", "Our approach", "Contact"],
        "hero_title": "Nutrition, but differently",
        "hero_sub": "Entrust the management of your crops to specialists — AgriLab, an agronomic analysis laboratory.",
        "hero_strong": "Feeding your crops is our specialty.",
        "services_intro": "Below are the services of our laboratory.",
        "services_title": "Our services",
        "why_title": "Why AgriLab?",
        "years": "Years of experience",
        "crops": "Crops supported",
        "reactivity": "Responsiveness",
        "testimonials_title": "What our clients say about us",
        "partners_title": "Our partners",
        "approach_title": "Our approach",
        "approach_intro": "At AgriLab, with more than 12 years of experience, our team of professionals is perfectly positioned to support you in the successful delivery of your agricultural projects. Our commitment to your success is unwavering.",
        "support_title": "Support by AgriLab",
        "support_text": "We go beyond analysis by offering an in-depth interpretation of our results, in writing or through a personalized phone call. In addition to this interpretation, we provide agronomic advice delivered by an experienced expert.",
        "purpose_title": "What are these analyses for?",
        "purpose_items": [
            "Diagnosing the origin of nutritional problems",
            "Saving fertilizer on excess elements",
            "Preventing crop damage from toxicities",
            "Achieving better yield and quality",
        ],
        "contact_title": "Get in touch",
        "send_title": "Send a message",
        "name": "Name",
        "email": "Email",
        "message": "Message",
        "send": "Send",
        "success": "Thank you! Your message has been sent (demo).",
        "more_info": "Contact us for more information and a personalized quote.",
        "footer_by": "Design & production by AgriLab",
        "services": [
            ("Soil analysis", "Soil analysis is a decision-support tool to adapt fertilization to each plot."),
            ("Irrigation water analysis", "Water quality and composition determine the success of fertigation."),
            ("Leaf analysis", "Plant material analysis is essential to monitor the nutritional status of crops."),
            ("Fertilizer analysis", "Optimize your inputs for precise and cost-effective fertilization."),
            ("Substrate analysis", "Analysis of substrates and fertilizers for soilless crops."),
            ("Nutrient solution analysis", "Analysis of nutrient solutions, soil solution and drainage."),
            ("Heavy metals analysis", "Protect your crops and health through heavy metal control."),
            ("Residues", "Pesticide residue analyses to guarantee the compliance of your products."),
            ("Environment", "Let us commit to a sustainable future: soils, waters and waste."),
            ("Phytopathology", "Take care of your crops: diagnosis of diseases and pests."),
            ("Microbiology", "Microbiological analyses for food safety and hygiene."),
            ("Training", "Specialized training in fertigation and agronomic analyses."),
            ("Fertigation management", "Everything starts with diagnosis for precise fertigation management."),
        ],
        "testimonials": [
            ("AgriLab's analyses allowed me to track the nutritional level of my orchard with precision.", "Latifa Slami", "Slami Farm"),
            ("Investing in analyses has never been an extra cost: it is an investment in precision.", "Hassan", "Farm manager"),
            ("The analyses allowed me to track the nutritional level of my orchard with precision.", "Adil Benkirane", "Quality manager"),
        ],
        "partners": ["ONSSA", "Domaines", "Syngenta", "Copag", "Arysta", "Canavese"],
    },
    "ar": {
        "title": "AgriLab | مختبر التحاليل الزراعية",
        "tagline": "مختبر تحليل زراعي، زراعي-غذائي وبيئي",
        "nav": ["الرئيسية", "الخدمات", "نهجنا", "اتصل بنا"],
        "hero_title": "التغذية، ولكن بشكل مختلف",
        "hero_sub": "عهد بإدارة محاصيلك إلى متخصصين — AgriLab، مختبر التحاليل الزراعية.",
        "hero_strong": "تغذية محاصيلك هي تخصصنا.",
        "services_intro": "فيما يلي خدمات مختبرنا.",
        "services_title": "خدماتنا",
        "why_title": "لماذا AgriLab؟",
        "years": "سنوات من الخبرة",
        "crops": "المحاصيل المدعومة",
        "reactivity": "الاستجابة",
        "testimonials_title": "ما يقوله عملاؤنا عنا",
        "partners_title": "شركاؤنا",
        "approach_title": "نهجنا",
        "approach_intro": "في AgriLab، بخبرة تزيد عن 12 سنة، فريقنا من المهنيين في وضع مثالي لمرافقتكم في إنجاح مشاريعكم الزراعية. التزامنا بنجاحكم لا يتزعزع.",
        "support_title": "مرافقة AgriLab",
        "support_text": "نحن نذهب أبعد من التحليل من خلال تقديم تفسير معمّق لنتائجنا، كتابياً أو عبر اتصال هاتفي شخصي. بالإضافة إلى هذا التفسير، نقدم لكم نصائح زراعية من خبير متمرس.",
        "purpose_title": "لماذا هذه التحاليل؟",
        "purpose_items": [
            "تشخيص أصل المشاكل التغذوية",
            "توفير الأسمدة في العناصر الزائدة",
            "منع تلف المحاصيل بسبب السمية",
            "الحصول على مردود ونوعية أفضل",
        ],
        "contact_title": "اتصل بنا",
        "send_title": "إرسال رسالة",
        "name": "الاسم",
        "email": "البريد الإلكتروني",
        "message": "الرسالة",
        "send": "إرسال",
        "success": "شكراً! تم إرسال رسالتك (تجريبي).",
        "more_info": "اتصل بنا لمزيد من المعلومات وعرض سعر مخصص.",
        "footer_by": "تصميم وإنتاج AgriLab",
        "services": [
            ("تحليل التربة", "تحليل التربة أداة لاتخاذ القرار لملاءمة التسميد مع كل قطعة."),
            ("تحليل ماء الري", "جودة الماء وتركيبه يحددان نجاح التسميد بالري."),
            ("تحليل الأوراق", "تحليل المادة النباتية ضروري لمتابعة الحالة التغذوية للمحاصيل."),
            ("تحليل الأسمدة", "تحسين المدخلات من أجل تسميد دقيق واقتصادي."),
            ("تحليل الأوساط", "تحليل الأوساط والأسمدة للمحاصيل بدون تربة."),
            ("تحليل المحاليل المغذية", "تحليل المحاليل المغذية، محلول التربة والصرف."),
            ("تحليل المعادن الثقيلة", "حماية محاصيلك وصحتك من خلال مراقبة المعادن الثقيلة."),
            ("البقايا", "تحليل بقايا المبيدات لضمان مطابقة منتجاتك."),
            ("البيئة", "لنتعهد بمستقبل مستدام: التربة، الماء والفضلات."),
            ("أمراض النبات", "اعتن بمحاصيلك: تشخيص الأمراض والآفات."),
            ("الميكروبيولوجيا", "تحاليل ميكروبيولوجية لسلامة الأغذية والنظافة."),
            ("التكوين", "تكوين متخصص في التسميد بالري والتحاليل الزراعية."),
            ("إدارة التسميد بالري", "كل شيء يبدأ بالتشخيص لإدارة دقيقة للتسميد بالري."),
        ],
        "testimonials": [
            ("تحاليل AgriLab سمحت لي بمتابعة المستوى التغذوي لبستاني بدقة.", "لطيفة سلامي", "مزرعة سلامي"),
            ("الاستثمار في التحاليل لم يكن أبداً تكلفة إضافية، بل استثمار في الدقة.", "حسن", "مدير مزرعة"),
            ("التحاليل سمحت لي بمتابعة المستوى التغذوي لبستاني بدقة.", "عادل بنكيران", "مسؤول الجودة"),
        ],
        "partners": ["ONSSA", "Domaines", "Syngenta", "Copag", "Arysta", "Canavese"],
    },
}

COMPANY = "AgriLab"
ADDRESS = "12 Boulevard d'Egypte - Résidence al mouahidine - Ville Nouvelle - Fès"
PHONES = ["05 35653674", "05 35654267"]
EMAILS = ["admin@agrilab.ma", "info@agrilab.be"]
DOMAIN = "agrilab.ma"

lang_code = st.session_state.lang
t = T[lang_code]
is_ar = lang_code == "ar"

# ---------- Styles ----------
_font_css = ""
if is_ar and _vip_rawy_b64:
    _font_css = f"""
    @font-face {{
        font-family: 'VIP Rawy';
        src: url('data:font/otf;base64,{_vip_rawy_b64}') format('opentype');
        font-weight: normal;
        font-style: normal;
    }}
    body, .stApp, .stMarkdown, .stText, h1, h2, h3, h4, p, span, div {{
        font-family: 'VIP Rawy', sans-serif !important;
    }}
    """
else:
    _font_css = """
    @import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@300;400;600;700&display=swap');
    body, .stApp, .stMarkdown, .stText, h1, h2, h3, h4, p, span, div {
        font-family: 'Comfortaa', sans-serif !important;
    }
    """

_dir_css = "direction: rtl; text-align: right;" if is_ar else "direction: ltr; text-align: left;"

st.markdown(
    f"""
    <style>
    {_font_css}
    .hero {{
        background: linear-gradient(135deg, #1f4d2b 0%, #3a7d44 100%);
        color: white;
        padding: 3rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        {_dir_css}
    }}
    .hero h1 {{ color: white; font-size: 2.6rem; margin-bottom: 0.5rem; }}
    .hero p {{ color: #e8f3ea; font-size: 1.2rem; }}
    .card {{
        background: #f7faf7;
        border: 1px solid #e0e9e0;
        border-radius: 10px;
        padding: 1.2rem;
        height: 100%;
    }}
    .card h3 {{ color: #1f4d2b; }}
    .section-title {{ color: #1f4d2b; border-bottom: 3px solid #3a7d44; padding-bottom: .4rem; display: inline-block; }}
    .contact-box {{ background: #f0f6f1; padding: 1.2rem; border-radius: 10px; {_dir_css} }}
    .footer {{ color: #666; font-size: .85rem; text-align: center; padding: 1.5rem 0; }}
    .stApp {{ {_dir_css} }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Sidebar ----------
st.sidebar.title(f"🌾 {COMPANY}")
lang_choice = st.sidebar.selectbox(
    "Language / Langue / اللغة",
    list(_LANGS.keys()),
    index=list(_LANGS.values()).index(lang_code),
)
new_code = _LANGS[lang_choice]
if new_code != lang_code:
    st.session_state.lang = new_code
    st.rerun()

page = st.sidebar.radio("Navigation", t["nav"])

st.sidebar.markdown("---")
st.sidebar.markdown(f"**{COMPANY}**  \n{t['tagline']}")
st.sidebar.markdown(f"📞 " + " / ".join(PHONES))
st.sidebar.markdown(f"✉️ " + " / ".join(EMAILS))
st.sidebar.markdown(f"📍 {ADDRESS}")

# ---------- Pages ----------
if page == t["nav"][0]:
    st.markdown(
        f"""
        <div class="hero">
            <h1>{t['hero_title']}</h1>
            <p>{t['hero_sub']}</p>
            <p><strong>{t['hero_strong']}</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"## {t['services_title']}")
    st.markdown(t["services_intro"])
    cols = st.columns(3)
    for i, (name, desc) in enumerate(t["services"][:6]):
        with cols[i % 3]:
            st.markdown(f'<div class="card"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
            st.write("")

    st.markdown(f"## {t['why_title']}")
    c1, c2, c3 = st.columns(3)
    c1.metric(t["years"], "12+")
    c2.metric(t["crops"], "Toutes" if lang_code == "fr" else ("All" if lang_code == "en" else "جميع"))
    c3.metric(t["reactivity"], "Urgences" if lang_code == "fr" else ("Urgent" if lang_code == "en" else "عاجل"))

    st.markdown(f"## {t['testimonials_title']}")
    for quote, name, role in t["testimonials"]:
        st.info(f"« {quote} »\n\n— **{name}**, {role}")

    st.markdown(f"## {t['partners_title']}")
    st.write(" · ".join(t["partners"]))

elif page == t["nav"][1]:
    st.markdown(f'<h2 class="section-title">{t["services_title"]}</h2>', unsafe_allow_html=True)
    st.write("")
    st.write(t["services_intro"])
    for name, desc in t["services"]:
        with st.expander(name):
            st.write(desc)
            st.write(t["more_info"])

elif page == t["nav"][2]:
    st.markdown(f'<h2 class="section-title">{t["approach_title"]}</h2>', unsafe_allow_html=True)
    st.write("")
    st.write(t["approach_intro"])
    st.markdown(f"### {t['support_title']}")
    st.write(t["support_text"])
    st.markdown(f"### {t['purpose_title']}")
    for b in t["purpose_items"]:
        st.write(f"- {b}")

elif page == t["nav"][3]:
    st.markdown(f'<h2 class="section-title">{t["contact_title"]}</h2>', unsafe_allow_html=True)
    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="contact-box">', unsafe_allow_html=True)
        st.markdown(f"**{COMPANY}**")
        st.markdown(f"📍 {ADDRESS}")
        st.markdown("📞 " + " / ".join(PHONES))
        st.markdown("✉️ " + " / ".join(EMAILS))
        st.markdown(f"🌐 {DOMAIN}")
        st.markdown("</div>", unsafe_allow_html=True)
    with c2:
        st.markdown(f"#### {t['send_title']}")
        with st.form("contact"):
            st.text_input(t["name"])
            st.text_input(t["email"])
            st.text_area(t["message"])
            submitted = st.form_submit_button(t["send"])
            if submitted:
                st.success(t["success"])

st.markdown("---")
st.markdown(
    f'<div class="footer">© {COMPANY} — {t["tagline"]} · {t["footer_by"]}</div>',
    unsafe_allow_html=True,
)
