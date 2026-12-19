"""Shared layout blocks: top bar, section headings, call-to-action, footer."""

import streamlit as st

from core import settings
from core.styles import logo_data_uri
from core.version import __version__


def link(page: int, lang: str) -> str:
    return f"?page={page}&lang={lang}"


def _logo_img() -> str:
    uri = logo_data_uri()
    return f'<img src="{uri}" alt="{settings.COMPANY} logo">' if uri else "🌾"


def topbar(lang: str, t: dict, current_page: int) -> None:
    nav_html = ""
    for i, label in enumerate(t["nav"]):
        cls = "navlink active" if i == current_page else "navlink"
        nav_html += f'<a class="{cls}" href="{link(i, lang)}" target="_self">{label}</a>'

    short = {"fr": "FR", "en": "EN", "ar": "AR"}
    lang_html = ""
    for code in settings.LANGS.values():
        cls = "on" if code == lang else ""
        lang_html += (
            f'<a class="{cls}" href="{link(current_page, code)}" target="_self">'
            f"{short[code]}</a>"
        )

    st.markdown(
        f"""
        <div class="topbar">
            <a class="brand" href="{link(0, lang)}" target="_self">
                {_logo_img()}
                <div>
                    <div class="brand-name">{settings.COMPANY}</div>
                    <div class="brand-sub">{settings.DOMAIN} <span class="version-badge">v{__version__}</span></div>
                </div>
            </a>
            <div class="navlinks">{nav_html}</div>
            <div class="langpill">{lang_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section(kicker: str, title: str, text: str = "", action: str = "") -> None:
    action_html = f'<div>{action}</div>' if action else ""
    text_html = f"<p>{text}</p>" if text else ""
    st.markdown(
        f'<div class="sec"><div><div class="sec-kicker">{kicker}</div>'
        f"<h2>{title}</h2>{text_html}</div>{action_html}</div>",
        unsafe_allow_html=True,
    )


def cta(t: dict, lang: str) -> None:
    st.markdown(
        f"""
        <div class="cta">
            <div>
                <h2>{t['cta_title']}</h2>
                <p>{t['cta_text']}</p>
            </div>
            <a class="btn btn-primary" href="{link(3, lang)}" target="_self">{t['hero_cta2']} →</a>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer(lang: str, t: dict) -> None:
    nav_links = "".join(
        f'<p><a href="{link(i, lang)}" target="_self">{label}</a></p>'
        for i, label in enumerate(t["nav"])
    )
    st.markdown(
        f"""
        <div class="footer">
            <div class="footer-grid">
                <div>
                    <div class="footer-brand">{_logo_img()}
                        <h4 style="margin:0;">{settings.COMPANY}</h4></div>
                    <p>{t['tagline']}</p>
                </div>
                <div>
                    <h4>{t['nav'][0]}</h4>
                    {nav_links}
                </div>
                <div>
                    <h4>{t['contact_heading']}</h4>
                    <p>📍 {settings.ADDRESS}</p>
                    <p>📞 {" / ".join(settings.PHONES)}</p>
                    <p>✉️ {" / ".join(settings.EMAILS)}</p>
                </div>
            </div>
            <div class="footer-bottom">© {settings.COMPANY} — {t['tagline']} · {t['footer_by']} · <span class="version-badge">v{__version__}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
