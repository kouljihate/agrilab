"""Load the style sheet and fonts from static/ and inject them into the app."""

import base64
import streamlit as st

from core import settings


def _font_face(is_ar: bool) -> str:
    if is_ar and settings.ARABIC_FONT.exists():
        b64 = base64.b64encode(settings.ARABIC_FONT.read_bytes()).decode("ascii")
        return f"""
    @font-face {{
        font-family: 'VIP Rawy';
        src: url('data:font/otf;base64,{b64}') format('opentype');
        font-weight: normal;
        font-style: normal;
    }}
    body, .stApp, .stMarkdown, .stText, h1, h2, h3, h4, p, span, div, a, button, input, textarea {{
        font-family: 'VIP Rawy', sans-serif !important;
    }}
    """
    return """
    @import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@300;400;500;600;700&display=swap');
    body, .stApp, .stMarkdown, .stText, h1, h2, h3, h4, p, span, div, a, button, input, textarea {
        font-family: 'Comfortaa', sans-serif !important;
    }
    """


def inject_css(is_ar: bool) -> None:
    """Read static/css/style.css and replace its tokens for the current language."""
    css = settings.STYLE_SHEET.read_text(encoding="utf-8")
    bg_uri = background_data_uri()
    tokens = {
        "__FONT_FACE__": _font_face(is_ar),
        "__BG_IMAGE__": f'url("{bg_uri}")' if bg_uri else "none",
        "__DIR__": "rtl" if is_ar else "ltr",
        "__ALIGN__": "right" if is_ar else "left",
        "__SELF__": "flex-end" if is_ar else "flex-start",
        "__HERO_P_OFFSET__": "margin-inline-start: auto;" if is_ar else "",
        "__ROOT_FS__": "html { font-size: 19px !important; }" if is_ar else "",
    }
    for key, value in tokens.items():
        css = css.replace(key, value)
    base = ""
    if settings.TAILWIND_SHEET.exists():
        base = settings.TAILWIND_SHEET.read_text(encoding="utf-8") + "\n"
    st.markdown(f"<style>{base}{css}</style>", unsafe_allow_html=True)


def background_data_uri() -> str:
    """Return the page background image as a data URI."""
    if not settings.BACKGROUND.exists():
        return ""
    b64 = base64.b64encode(settings.BACKGROUND.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def logo_data_uri() -> str:
    """Return the logo as a data URI so it renders inside HTML blocks."""
    if not settings.LOGO.exists():
        return ""
    b64 = base64.b64encode(settings.LOGO.read_bytes()).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"
