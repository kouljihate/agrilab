"""AgriLab - entry point. Routes pages and draws the shared layout."""

import streamlit as st

from core import settings
from core.i18n import T
from core.styles import inject_css
from ui import pages
from ui.layout import footer, topbar

st.set_page_config(
    page_title="AgriLab | Laboratoire d'analyses agricoles",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------- Session state ----------
st.session_state.setdefault("lang", settings.DEFAULT_LANG)
st.session_state.setdefault("page", 0)

# ---------- URL parameters (?lang=..&page=..) ----------
qp = st.query_params
if qp.get("lang") in settings.LANGS.values():
    st.session_state.lang = qp["lang"]
if qp.get("page", "").isdigit() and 0 <= int(qp["page"]) <= 4:
    st.session_state.page = int(qp["page"])

lang = st.session_state.lang
page_index = st.session_state.page
t = T[lang]

# ---------- Style ----------
inject_css(is_ar=lang == "ar")

# ---------- Layout ----------
topbar(lang, t, page_index)

ROUTES = {
    0: pages.render_home,
    1: pages.render_services,
    2: pages.render_approach,
    3: pages.render_contact,
    4: pages.render_devis,
}
ROUTES[page_index](lang, t)

footer(lang, t)
