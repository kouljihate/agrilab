"""Load the style sheet and fonts from static/ and inject them into the app."""

import base64
import streamlit as st

from core import settings


def _font_face(is_ar: bool) -> str:
    faces = []
    if is_ar and settings.ARABIC_FONT.exists():
        b64 = base64.b64encode(settings.ARABIC_FONT.read_bytes()).decode("ascii")
        faces.append(f"""
    @font-face {{
        font-family: 'VIP Rawy';
        src: url('data:font/otf;base64,{b64}') format('opentype');
        font-weight: normal;
        font-style: normal;
    }}""")
    for path, urange in (
        (settings.LATIN_FONT_EXT, "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF"),
        (settings.LATIN_FONT, "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"),
    ):
        if path.exists():
            b64 = base64.b64encode(path.read_bytes()).decode("ascii")
            faces.append(f"""
    @font-face {{
        font-family: 'Comfortaa';
        src: url('data:font/woff2;base64,{b64}') format('woff2');
        font-weight: 300 700;
        font-style: normal;
        font-display: swap;
        unicode-range: {urange};
    }}""")
    # Arabic text uses VIP Rawy. Latin letters, digits and symbols fall back
    # to Comfortaa, so all numbers stay in Comfortaa in every language.
    stack = "'Comfortaa', 'VIP Rawy', sans-serif" if is_ar else "'Comfortaa', sans-serif"
    return "".join(faces) + f"""
    :root {{ --default-font-family: {stack}; }}
    html, body, .stApp, .stMarkdown, .stText, h1, h2, h3, h4, h5, h6, p, span, div, a, button, input, textarea, label, select {{
        font-family: {stack} !important;
    }}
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
