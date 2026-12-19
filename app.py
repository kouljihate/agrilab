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
        "features": [
            ("Une fertigation de précision", "Pilotez la fertilisation de vos cultures avec précision."),
            ("Un rendement optimal et économie d'engrais", "Maximisez le rendement tout en réduisant les coûts."),
            ("Diagnostic 1ère étape", "Bien diagnostiquer la source du problème pour une meilleure recommandation."),
        ],
        "expertise_title": "Expertise éprouvée",
        "expertise_text": "Avec plus de 12 ans d'expérience dans le domaine de la fertigation et des analyses agronomiques.",
        "engagement_title": "Engagement environnemental",
        "engagement_text": "Nos recommandations visent à maximiser l'efficacité de la fertilisation tout en réduisant l'impact environnemental.",
        "change_title": "Faites un grand changement dans votre activité.",
        "change_text": "Chez AgriLab, avec plus de 12 ans d'expérience, notre équipe de professionnels est parfaitement positionnée pour vous accompagner dans la réalisation réussie de vos projets agricoles. Notre engagement envers votre réussite est inébranlable.",
        "analyses_complete": "Analyses Complètes",
        "interpretation": "Interprétation Adéquate et pertinente",
        "years": "Années d'expérience",
        "years_val": "12",
        "services_intro": "Ci-dessous les services de notre laboratoire.",
        "services_title": "Services de AgriLab",
        "services_page_title": "Services",
        "why_title": "Pourquoi AgriLab ?",
        "crops": "Cultures accompagnées",
        "crops_val": "Toutes",
        "reactivity": "Réactivité",
        "reactivity_val": "Urgences",
        "why_items": [
            "Expérience: Plus de 12 ans d'expérience dans le domaine de la nutrition des plantes",
            "Large spectre des cultures: Nous travaillons sur presque toutes les cultures pratiquées et à haute valeur ajoutée",
            "Proximité: Nos services sont très réactifs pour répondre à vos urgences",
        ],
        "testimonials_title": "Ce que nos clients disent de nous",
        "partners_title": "Nos partenaires",
        "approach_title": "Notre démarche",
        "approach_intro": "Chez AgriLab, avec plus de 12 ans d'expérience, notre équipe de professionnels est parfaitement positionnée pour vous accompagner dans la réalisation réussie de vos projets agricoles. Notre engagement envers votre réussite est inébranlable.",
        "support_title": "Accompagnement par AgriLab",
        "support_text": "Nous nous engageons à aller au-delà de l'analyse en offrant une interprétation approfondie de nos résultats, que ce soit par écrit ou au travers d'un échange téléphonique personnalisé. En plus de cette interprétation, nous vous fournissons des conseils agronomiques, délivrés par un expert chevronné dans le domaine.",
        "purpose_title": "A quoi servent ces analyses ?",
        "purpose_items": [
            "Le diagnostic de l'origine des problèmes d'ordre nutritionnels",
            "L'économie d'engrais pour les éléments en excès",
            "La prévention des endommagements des cultures suite à des toxicités",
            "L'obtention d'un meilleur rendement et une meilleure qualité",
        ],
        "news_title": "Actualités",
        "news_intro": "Besoin d'en savoir plus sur les activités de AgriLab?",
        "news_items": [
            ("3 février 2026", "Articles", "Fertigation des agrumes : journée technique organisée par AgriLab"),
            ("1 mars 2025", "Ferti lab", "Les analyses de résidus de pesticides chez AgriLab 2025"),
            ("1 février 2025", "Articles", "Analyse des engrais au laboratoire des analyses agronomiques AgriLab 2025"),
            ("19 novembre 2024", "Ferti lab", "Analyses d'eau, apports, drainage et solutions en 8 heures : un délai désormais possible avec AgriLab"),
        ],
        "contact_title": "Entrer en contact",
        "send_title": "Envoyer un message",
        "name": "Nom",
        "email": "Email",
        "message": "Message",
        "send": "Envoyer",
        "success": "Merci ! Votre message a été envoyé (démo).",
        "more_info": "En savoir plus",
        "footer_by": "Conception & réalisation par AGADIR CONCEPT",
        "services": [
            ("Analyse des Métaux Lourds", "Analyse des Métaux Lourds : Protégez vos cultures et votre santé."),
            ("Analyse des engrais", "Analyse des engrais : Optimisez vos apports pour une fertilisation précise."),
            ("Résidus", "Analyses des résidus de pesticides pour garantir la conformité."),
            ("Environnement", "Environnement : Engageons-nous pour un futur durable."),
            ("Phytopathologie", "Phytopathologie : Prenez soin de vos cultures."),
            ("Microbiologie", "Les analyses microbiologiques pour la sécurité alimentaire."),
            ("Formation", "Formation spécialisée en fertigation des cultures."),
            ("Analyse des substrats", "Analyse des substrats et des fertilisants."),
            ("Analyse des solutions nutritives", "Analyse des solutions nutritives, solution du sol et drainage."),
            ("Analyse du sol", "L'analyse du sol est un outil d'aide à la décision."),
            ("Pilotage de la fertigation", "Pilotage de la fertigation : tout commence par le diagnostic."),
            ("Analyse de l'eau d'irrigation", "La qualité de l'eau et sa composition déterminent la réussite."),
            ("Analyse des feuilles", "L'analyse du matériel végétal est essentielle."),
        ],
        "testimonials": [
            ("Les analyses de AgriLab m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger", "Latifa Slami", "Ferme Slami"),
            ("L'investissement dans les analyses n'a jamais été une charge supplémentaire, au contraire, c'est un investissement dans la précision et l'économie des engrais et de l'eau tout en ayant le meilleur développement de nos cultures!", "Hassan", "Gerant ferme"),
            ("Les analyses m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger", "Adil Benkirane", "Responsable Qualité"),
        ],
        "partners": ["zaouia", "tomnature", "syngenta", "sofprim", "saoas", "quality-been", "onssa", "krarma", "ibes", "domaines", "copag", "canavese", "arysta", "drisscoll", "pepper_world_logo", "logo-cmgp-2"],
    },
    "en": {
        "title": "AgriLab | Agronomic analysis laboratory",
        "tagline": "Agricultural, agri-food and environmental analysis laboratory",
        "nav": ["Home", "Services", "Our approach", "Contact"],
        "hero_title": "Nutrition, but differently",
        "hero_sub": "Entrust the management of your crops to specialists — AgriLab, an agronomic analysis laboratory.",
        "hero_strong": "Feeding your crops is our specialty.",
        "features": [
            ("Precision fertigation", "Drive the fertilization of your crops with precision."),
            ("Optimal yield and fertilizer savings", "Maximize yield while reducing costs."),
            ("Diagnosis as first step", "Properly diagnose the source of the problem for a better recommendation."),
        ],
        "expertise_title": "Proven expertise",
        "expertise_text": "With more than 12 years of experience in fertigation and agronomic analyses.",
        "engagement_title": "Environmental commitment",
        "engagement_text": "Our recommendations aim to maximize fertilization efficiency while reducing environmental impact.",
        "change_title": "Make a big change in your activity.",
        "change_text": "At AgriLab, with more than 12 years of experience, our team of professionals is perfectly positioned to support you in the successful delivery of your agricultural projects. Our commitment to your success is unwavering.",
        "analyses_complete": "Complete Analyses",
        "interpretation": "Adequate and relevant interpretation",
        "years": "Years of experience",
        "years_val": "12",
        "services_intro": "Below are the services of our laboratory.",
        "services_title": "Services of AgriLab",
        "services_page_title": "Services",
        "why_title": "Why AgriLab?",
        "crops": "Crops supported",
        "crops_val": "All",
        "reactivity": "Responsiveness",
        "reactivity_val": "Urgent",
        "why_items": [
            "Experience: More than 12 years of experience in plant nutrition",
            "Wide range of crops: We work on almost all crops grown, including high-value ones",
            "Proximity: Our services are very responsive to your emergencies",
        ],
        "testimonials_title": "What our clients say about us",
        "partners_title": "Our partners",
        "approach_title": "Our approach",
        "approach_intro": "At AgriLab, with more than 12 years of experience, our team of professionals is perfectly positioned to support you in the successful delivery of your agricultural projects. Our commitment to your success is unwavering.",
        "support_title": "Support by AgriLab",
        "support_text": "We go beyond analysis by offering an in-depth interpretation of our results, in writing or through a personalized phone call. In addition to this interpretation, we provide agronomic advice delivered by an experienced expert in the field.",
        "purpose_title": "What are these analyses for?",
        "purpose_items": [
            "Diagnosing the origin of nutritional problems",
            "Saving fertilizer on excess elements",
            "Preventing crop damage from toxicities",
            "Achieving better yield and quality",
        ],
        "news_title": "News",
        "news_intro": "Need to know more about AgriLab activities?",
        "news_items": [
            ("February 3, 2026", "Articles", "Citrus fertigation: technical day organized by AgriLab"),
            ("March 1, 2025", "Ferti lab", "Pesticide residue analyses at AgriLab 2025"),
            ("February 1, 2025", "Articles", "Fertilizer analysis at the agronomic analysis laboratory AgriLab 2025"),
            ("November 19, 2024", "Ferti lab", "Water analyses, inputs, drainage and solutions in 8 hours: now possible with AgriLab"),
        ],
        "contact_title": "Get in touch",
        "send_title": "Send a message",
        "name": "Name",
        "email": "Email",
        "message": "Message",
        "send": "Send",
        "success": "Thank you! Your message has been sent (demo).",
        "more_info": "Learn more",
        "footer_by": "Design & production by AGADIR CONCEPT",
        "services": [
            ("Heavy Metals Analysis", "Heavy Metals Analysis: Protect your crops and your health."),
            ("Fertilizer Analysis", "Fertilizer Analysis: Optimize your inputs for precise fertilization."),
            ("Residues", "Residue analyses to guarantee the compliance of your products."),
            ("Environment", "Environment: Let us commit to a sustainable future."),
            ("Phytopathology", "Phytopathology: Take care of your crops."),
            ("Microbiology", "Microbiological analyses for food safety."),
            ("Training", "Specialized training in crop fertigation."),
            ("Substrate Analysis", "Analysis of substrates and fertilizers."),
            ("Nutrient Solution Analysis", "Analysis of nutrient solutions, soil solution and drainage."),
            ("Soil Analysis", "Soil analysis is a decision-support tool."),
            ("Fertigation Management", "Fertigation management: everything starts with diagnosis."),
            ("Irrigation Water Analysis", "Water quality and composition determine success."),
            ("Leaf Analysis", "Plant material analysis is essential."),
        ],
        "testimonials": [
            ("AgriLab's analyses allowed me to track the nutritional level of my orchard with precision.", "Latifa Slami", "Slami Farm"),
            ("Investing in analyses has never been an extra cost; on the contrary, it is an investment in precision and in saving fertilizer and water while achieving the best crop development!", "Hassan", "Farm manager"),
            ("The analyses allowed me to track the nutritional level of my orchard with precision.", "Adil Benkirane", "Quality manager"),
        ],
        "partners": ["zaouia", "tomnature", "syngenta", "sofprim", "saoas", "quality-been", "onssa", "krarma", "ibes", "domaines", "copag", "canavese", "arysta", "drisscoll", "pepper_world_logo", "logo-cmgp-2"],
    },
    "ar": {
        "title": "AgriLab | مختبر التحاليل الزراعية",
        "tagline": "مختبر تحليل زراعي، زراعي-غذائي وبيئي",
        "nav": ["الرئيسية", "الخدمات", "نهجنا", "اتصل بنا"],
        "hero_title": "التغذية، ولكن بشكل مختلف",
        "hero_sub": "عهد بإدارة محاصيلك إلى متخصصين — AgriLab، مختبر التحاليل الزراعية.",
        "hero_strong": "تغذية محاصيلك هي تخصصنا.",
        "features": [
            ("تسميد بالري بدقة", "قم بقيادة تسميد محاصيلك بدقة."),
            ("مردود مثالي وتوفير الأسمدة", "تعظيم المردود مع تقليل التكاليف."),
            ("التشخيص خطوة أولى", "تشخيص مصدر المشكلة بشكل صحيح لتقديم توصية أفضل."),
        ],
        "expertise_title": "خبرة مثبتة",
        "expertise_text": "بخبرة تزيد عن 12 سنة في التسميد بالري والتحاليل الزراعية.",
        "engagement_title": "التزام بيئي",
        "engagement_text": "تهدف توصياتنا إلى تعظيم كفاءة التسميد مع تقليل التأثير البيئي.",
        "change_title": "قم بتغيير كبير في نشاطك.",
        "change_text": "في AgriLab، بخبرة تزيد عن 12 سنة، فريقنا من المهنيين في وضع مثالي لمرافقتكم في إنجاح مشاريعكم الزراعية. التزامنا بنجاحكم لا يتزعزع.",
        "analyses_complete": "تحاليل كاملة",
        "interpretation": "تفسير مناسب وملائم",
        "years": "سنوات من الخبرة",
        "years_val": "12",
        "services_intro": "فيما يلي خدمات مختبرنا.",
        "services_title": "خدمات AgriLab",
        "services_page_title": "الخدمات",
        "why_title": "لماذا AgriLab؟",
        "crops": "المحاصيل المدعومة",
        "crops_val": "جميع",
        "reactivity": "الاستجابة",
        "reactivity_val": "عاجل",
        "why_items": [
            "خبرة: أكثر من 12 سنة من الخبرة في تغذية النبات",
            "طيف واسع من المحاصيل: نعمل على تقريباً جميع المحاصيل المزروعة، بما في ذلك ذات القيمة المضافة",
            "قرب: خدماتنا متجاوبة جداً لحالات الطوارئ",
        ],
        "testimonials_title": "ما يقوله عملاؤنا عنا",
        "partners_title": "شركاؤنا",
        "approach_title": "نهجنا",
        "approach_intro": "في AgriLab، بخبرة تزيد عن 12 سنة، فريقنا من المهنيين في وضع مثالي لمرافقتكم في إنجاح مشاريعكم الزراعية. التزامنا بنجاحكم لا يتزعزع.",
        "support_title": "مرافقة AgriLab",
        "support_text": "نحن نذهب أبعد من التحليل من خلال تقديم تفسير معمّق لنتائجنا، كتابياً أو عبر اتصال هاتفي شخصي. بالإضافة إلى هذا التفسير، نقدم لكم نصائح زراعية من خبير متمرس في المجال.",
        "purpose_title": "لماذا هذه التحاليل؟",
        "purpose_items": [
            "تشخيص أصل المشاكل التغذوية",
            "توفير الأسمدة في العناصر الزائدة",
            "منع تلف المحاصيل بسبب السمية",
            "الحصول على مردود ونوعية أفضل",
        ],
        "news_title": "أخبار",
        "news_intro": "هل تريد معرفة المزيد عن أنشطة AgriLab؟",
        "news_items": [
            ("3 فبراير 2026", "مقالات", "تسميد الحمضيات بالري: يوم تقني نظمته AgriLab"),
            ("1 مارس 2025", "Ferti lab", "تحاليل بقايا المبيدات في AgriLab 2025"),
            ("1 فبراير 2025", "مقالات", "تحليل الأسمدة في مختبر التحاليل الزراعية AgriLab 2025"),
            ("19 نوفمبر 2024", "Ferti lab", "تحاليل الماء، المدخلات، الصرف والحلول في 8 ساعات: أصبح ممكناً مع AgriLab"),
        ],
        "contact_title": "اتصل بنا",
        "send_title": "إرسال رسالة",
        "name": "الاسم",
        "email": "البريد الإلكتروني",
        "message": "الرسالة",
        "send": "إرسال",
        "success": "شكراً! تم إرسال رسالتك (تجريبي).",
        "more_info": "اعرف المزيد",
        "footer_by": "تصميم وإنتاج AGADIR CONCEPT",
        "services": [
            ("تحليل المعادن الثقيلة", "تحليل المعادن الثقيلة: احم محاصيلك وصحتك."),
            ("تحليل الأسمدة", "تحليل الأسمدة: حسّن مدخلاتك من أجل تسميد دقيق."),
            ("البقايا", "تحاليل البقايا لضمان مطابقة منتجاتك."),
            ("البيئة", "البيئة: لنتعهد بمستقبل مستدام."),
            ("أمراض النبات", "أمراض النبات: اعتن بمحاصيلك."),
            ("الميكروبيولوجيا", "تحاليل ميكروبيولوجية لسلامة الأغذية."),
            ("التكوين", "تكوين متخصص في تسميد المحاصيل بالري."),
            ("تحليل الأوساط", "تحليل الأوساط والأسمدة."),
            ("تحليل المحاليل المغذية", "تحليل المحاليل المغذية، محلول التربة والصرف."),
            ("تحليل التربة", "تحليل التربة أداة لاتخاذ القرار."),
            ("إدارة التسميد بالري", "إدارة التسميد بالري: كل شيء يبدأ بالتشخيص."),
            ("تحليل ماء الري", "جودة الماء وتركيبه يحددان النجاح."),
            ("تحليل الأوراق", "تحليل المادة النباتية ضروري."),
        ],
        "testimonials": [
            ("تحاليل AgriLab سمحت لي بمتابعة المستوى التغذوي لبستاني بدقة.", "لطيفة سلامي", "مزرعة سلامي"),
            ("الاستثمار في التحاليل لم يكن أبداً تكلفة إضافية، بل على العكس، هو استثمار في الدقة وتوفير الأسمدة والماء مع تحقيق أفضل تطور لمحاصيلنا!", "حسن", "مدير مزرعة"),
            ("التحاليل سمحت لي بمتابعة المستوى التغذوي لبستاني بدقة.", "عادل بنكيران", "مسؤول الجودة"),
        ],
        "partners": ["zaouia", "tomnature", "syngenta", "sofprim", "saoas", "quality-been", "onssa", "krarma", "ibes", "domaines", "copag", "canavese", "arysta", "drisscoll", "pepper_world_logo", "logo-cmgp-2"],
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
    .feature-box {{ background: #eef5ef; padding: 1rem; border-radius: 8px; text-align: center; }}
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

    # feature boxes
    fcols = st.columns(3)
    for i, (name, desc) in enumerate(t["features"]):
        with fcols[i]:
            st.markdown(f'<div class="feature-box"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)

    st.write("")
    # expertise + engagement
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"### {t['expertise_title']}")
        st.write(t["expertise_text"])
    with c2:
        st.markdown(f"### {t['engagement_title']}")
        st.write(t["engagement_text"])

    st.markdown(f"## {t['change_title']}")
    st.write(t["change_text"])

    # analyses complete / interpretation / years
    a1, a2, a3 = st.columns(3)
    a1.metric(t["analyses_complete"], "✔")
    a2.metric(t["interpretation"], "✔")
    a3.metric(t["years"], t["years_val"])

    st.markdown(f"## {t['services_title']}")
    st.markdown(t["services_intro"])
    cols = st.columns(3)
    for i, (name, desc) in enumerate(t["services"]):
        with cols[i % 3]:
            st.markdown(f'<div class="card"><h3>{name}</h3><p>{desc}</p><p><em>{t["more_info"]}</em></p></div>', unsafe_allow_html=True)
            st.write("")

    st.markdown(f"## {t['why_title']}")
    for item in t["why_items"]:
        st.write(f"- {item}")
    c1, c2, c3 = st.columns(3)
    c1.metric(t["years"], t["years_val"])
    c2.metric(t["crops"], t["crops_val"])
    c3.metric(t["reactivity"], t["reactivity_val"])

    st.markdown(f"## {t['testimonials_title']}")
    for quote, name, role in t["testimonials"]:
        st.info(f"« {quote} »\n\n— **{name}**, {role}")

    st.markdown(f"## {t['partners_title']}")
    st.write(" · ".join(t["partners"]))

    st.markdown(f"## {t['news_title']}")
    st.write(t["news_intro"])
    for date, cat, title in t["news_items"]:
        st.markdown(f"**{date}** — *{cat}*  \n{title}")

    st.markdown(f"## {t['contact_title']}")
    st.markdown(f"📍 {ADDRESS}  \n📞 " + " / ".join(PHONES) + "  \n✉️ " + " / ".join(EMAILS))

elif page == t["nav"][1]:
    st.markdown(f'<h2 class="section-title">{t["services_page_title"]}</h2>', unsafe_allow_html=True)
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
