import streamlit as st

st.set_page_config(
    page_title="AgriLab | Laboratoire d'analyses agricoles",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styles ----------
st.markdown(
    """
    <style>
    .hero {
        background: linear-gradient(135deg, #1f4d2b 0%, #3a7d44 100%);
        color: white;
        padding: 3rem 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
    }
    .hero h1 { color: white; font-size: 2.6rem; margin-bottom: 0.5rem; }
    .hero p { color: #e8f3ea; font-size: 1.2rem; }
    .card {
        background: #f7faf7;
        border: 1px solid #e0e9e0;
        border-radius: 10px;
        padding: 1.2rem;
        height: 100%;
        transition: transform .2s;
    }
    .card:hover { transform: translateY(-4px); box-shadow: 0 6px 18px rgba(0,0,0,.08); }
    .card h3 { color: #1f4d2b; }
    .section-title { color: #1f4d2b; border-bottom: 3px solid #3a7d44; padding-bottom: .4rem; display: inline-block; }
    .contact-box { background: #f0f6f1; padding: 1.2rem; border-radius: 10px; }
    .footer { color: #666; font-size: .85rem; text-align: center; padding: 1.5rem 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Data ----------
COMPANY = "AgriLab"
TAGLINE = "Laboratoire d'analyse agricole, agro-alimentaire et environnementales"
ADDRESS = "12 Boulevard d'Egypte - Résidence al mouahidine - Ville Nouvelle - Fès"
PHONES = ["05 35653674", "05 35654267"]
EMAILS = ["admin@agrilab.ma", "info@agrilab.be"]
DOMAIN = "agrilab.ma"

SERVICES = [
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
]

TESTIMONIALS = [
    ("Les analyses d'AgriLab m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger.", "Latifa Slami", "Ferme Slami"),
    ("L'investissement dans les analyses n'a jamais été une charge supplémentaire : c'est un investissement dans la précision.", "Hassan", "Gérant de ferme"),
    ("Les analyses m'ont permis de suivre avec exactitude le niveau nutritionnel de mon verger.", "Adil Benkirane", "Responsable Qualité"),
]

PARTNERS = ["ONSSA", "Domaines", "Syngenta", "Copag", "Arysta", "Canavese"]

# ---------- Sidebar ----------
st.sidebar.title(f"🌾 {COMPANY}")
page = st.sidebar.radio(
    "Navigation",
    ["Accueil", "Services", "Notre démarche", "Contact"],
)

st.sidebar.markdown("---")
st.sidebar.markdown(f"**{COMPANY}**  \\n{TAGLINE}")
st.sidebar.markdown(f"📞 " + " / ".join(PHONES))
st.sidebar.markdown(f"✉️ " + " / ".join(EMAILS))
st.sidebar.markdown(f"📍 {ADDRESS}")

# ---------- Pages ----------
if page == "Accueil":
    st.markdown(
        f"""
        <div class="hero">
            <h1>La nutrition, mais autrement</h1>
            <p>Confiez la gestion de vos cultures à des spécialistes — {COMPANY}, laboratoire des analyses agronomiques.</p>
            <p><strong>Nourrir vos cultures, c'est notre spécialité.</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("## Nos services")
    st.markdown("Ci-dessous les services de notre laboratoire.")
    cols = st.columns(3)
    for i, (name, desc) in enumerate(SERVICES[:6]):
        with cols[i % 3]:
            st.markdown(f'<div class="card"><h3>{name}</h3><p>{desc}</p></div>', unsafe_allow_html=True)
            st.write("")

    st.markdown("## Pourquoi AgriLab ?")
    c1, c2, c3 = st.columns(3)
    c1.metric("Années d'expérience", "12+")
    c2.metric("Cultures accompagnées", "Toutes")
    c3.metric("Réactivité", "Urgences")

    st.markdown("## Ce que nos clients disent de nous")
    for quote, name, role in TESTIMONIALS:
        st.info(f"« {quote} »\\n\\n— **{name}**, {role}")

    st.markdown("## Nos partenaires")
    st.write(" · ".join(PARTNERS))

elif page == "Services":
    st.markdown('<h2 class="section-title">Services</h2>', unsafe_allow_html=True)
    st.write("")
    st.write("Ci-dessous les services de notre laboratoire.")
    for name, desc in SERVICES:
        with st.expander(name):
            st.write(desc)
            st.write("Contactez-nous pour plus d'informations et un devis personnalisé.")

elif page == "Notre démarche":
    st.markdown('<h2 class="section-title">Notre démarche</h2>', unsafe_allow_html=True)
    st.write("")
    st.write(
        f"Chez {COMPANY}, avec plus de 12 ans d'expérience, notre équipe de professionnels est "
        "parfaitement positionnée pour vous accompagner dans la réalisation réussie de vos projets agricoles. "
        "Notre engagement envers votre réussite est inébranlable."
    )
    st.markdown("### Accompagnement par AgriLab")
    st.write(
        "Nous nous engageons à aller au-delà de l'analyse en offrant une interprétation approfondie de nos "
        "résultats, que ce soit par écrit ou au travers d'un échange téléphonique personnalisé. En plus de "
        "cette interprétation, nous vous fournissons des conseils agronomiques, délivrés par un expert."
    )
    st.markdown("### A quoi servent ces analyses ?")
    for b in [
        "Le diagnostic de l'origine des problèmes d'ordre nutritionnels",
        "L'économie d'engrais pour les éléments en excès",
        "La prévention des endommagements des cultures suite à des toxicités",
        "L'obtention d'un meilleur rendement et une meilleure qualité",
    ]:
        st.write(f"- {b}")

elif page == "Contact":
    st.markdown('<h2 class="section-title">Entrer en contact</h2>', unsafe_allow_html=True)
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
        st.markdown("#### Envoyer un message")
        with st.form("contact"):
            name = st.text_input("Nom")
            email = st.text_input("Email")
            msg = st.text_area("Message")
            submitted = st.form_submit_button("Envoyer")
            if submitted:
                st.success("Merci ! Votre message a été envoyé (démo).")

st.markdown("---")
st.markdown(
    f'<div class="footer">© {COMPANY} — {TAGLINE} · Conception & réalisation par AgriLab</div>',
    unsafe_allow_html=True,
)
