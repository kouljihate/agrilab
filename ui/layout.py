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


def _social_svg(name: str) -> str:
    icons = {
        "WhatsApp": """
            <path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18a8 8 0 0 1-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 20z"/>
            <path fill="currentColor" d="M9.2 7.4c-.2 0-.5.1-.7.3-.3.3-.9.9-.9 2s.8 2.2 1 2.5c.1.2 1.6 2.6 4.1 3.6 2 .8 2.5.7 2.9.6.5 0 1.6-.6 1.8-1.3.2-.6.2-1.2.2-1.3-.1-.1-.3-.2-.6-.3l-1.7-.8c-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.6.1-.3-.1-1.2-.4-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5L10 8c-.2-.4-.4-.4-.6-.4h-.2z"/>""",
        "Facebook": """
            <path fill="currentColor" d="M13.5 21v-7h2.4l.4-2.8h-2.8V9.4c0-.8.2-1.4 1.4-1.4h1.5V5.5c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2h-2.4V14h2.4v7h3z"/>""",
        "Instagram": """
            <rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="2"/>
            <circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/>
            <circle cx="17" cy="7" r="1.3" fill="currentColor"/>""",
        "LinkedIn": """
            <path fill="currentColor" d="M4.5 3.5a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM3 9h3v12H3V9zm5.5 0h2.9v1.7h.1c.4-.8 1.4-1.9 3.2-1.9 3.4 0 4 2.2 4 5.1V21h-3v-5.6c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9V21H8.5V9z"/>""",
        "YouTube": """
            <path fill="currentColor" d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2 26 26 0 0 0 2 12a26 26 0 0 0 .4 4.8 2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8A26 26 0 0 0 22 12a26 26 0 0 0-.4-4.8zM10 15.2V8.8L15.5 12 10 15.2z"/>""",
        "Email": """
            <rect x="2.5" y="5" width="19" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/>
            <path d="M3.5 7l8.5 6 8.5-6" fill="none" stroke="currentColor" stroke-width="2"/>""",
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{icons.get(name, "")}</svg>'


def footer(lang: str, t: dict) -> None:
    socials = "".join(
        f'<a class="social-btn" href="{url}" target="_blank" rel="noopener" '
        f'title="{name}" aria-label="{name}">{_social_svg(name)}</a>'
        for name, url in settings.SOCIALS
    )
    st.markdown(
        f"""
        <div class="footer">
            <div class="footer-grid">
                <div class="footer-col footer-brand-col">
                    <div class="footer-brand">{_logo_img()}
                        <div>
                            <h4 style="margin:0;">{settings.COMPANY}</h4>
                            <p style="margin:0;">{t['tagline']}</p>
                        </div>
                    </div>
                    <span class="version-badge">v{__version__}</span>
                </div>
                <div class="footer-col footer-social-col">
                    <div class="socials">{socials}</div>
                </div>
                <div class="footer-col footer-contact-col">
                    <p>📍 {settings.ADDRESS}</p>
                    <p>📞 {" / ".join(settings.PHONES)}</p>
                    <p>✉️ {" / ".join(settings.EMAILS)}</p>
                    <p>© {settings.COMPANY} · {t['footer_by']}</p>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
