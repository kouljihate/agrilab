"""Shared layout blocks: top bar, section headings, call-to-action, footer."""

from core import settings
from core.html import html_block
from core.styles import logo_data_uri
from core.version import __version__


def link(page: int, lang: str) -> str:
    return f"?page={page}&lang={lang}"


def _logo_img() -> str:
    uri = logo_data_uri()
    if uri:
        return (
            f'<img class="brand-logo w-10 h-10 rounded-xl shadow-md" '
            f'src="{uri}" alt="{settings.COMPANY} logo">'
        )
    return "🌾"


def topbar(lang: str, t: dict, current_page: int) -> None:
    nav_html = ""
    for i, label in enumerate(t["nav"]):
        cls = "btn btn-sm btn-primary" if i == current_page else "btn btn-sm btn-ghost"
        nav_html += (
            f'<a class="{cls}" href="{link(i, lang)}" target="_self">{label}</a>'
        )

    short = {"fr": "FR", "en": "EN", "ar": "AR"}
    lang_html = ""
    for code in settings.LANGS.values():
        cls = "join-item btn btn-xs btn-neutral" if code == lang else "join-item btn btn-xs btn-ghost"
        lang_html += (
            f'<a class="{cls}" href="{link(current_page, code)}" target="_self">'
            f"{short[code]}</a>"
        )

    html_block(
        f"""
        <nav class="topbar navbar" aria-label="AgriLab">
            <a class="brand" href="{link(0, lang)}" target="_self">
                {_logo_img()}
                <div>
                    <div class="brand-name">{settings.COMPANY}</div>
                    <div class="brand-sub">{settings.DOMAIN} <span class="badge badge-xs badge-outline badge-primary">v{__version__}</span></div>
                </div>
            </a>
            <div class="navlinks flex items-center gap-1 flex-wrap">{nav_html}</div>
            <div class="join">{lang_html}</div>
        </nav>
        """
    )


def section(kicker: str, title: str, text: str = "", action: str = "") -> None:
    action_html = f'<div class="flex items-center">{action}</div>' if action else ""
    text_html = f"<p>{text}</p>" if text else ""
    html_block(
        f'<div class="sec"><div><div class="sec-kicker">{kicker}</div>'
        f"<h2>{title}</h2>{text_html}</div>{action_html}</div>"
    )


def cta(t: dict, lang: str) -> None:
    html_block(
        f"""
        <div class="ab-cta">
            <div>
                <h2>{t['cta_title']}</h2>
                <p>{t['cta_text']}</p>
            </div>
            <a class="btn btn-secondary rounded-full px-7 shadow-lg" href="{link(3, lang)}" target="_self">{t['hero_cta2']} →</a>
        </div>
        """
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
        f'<a class="social-btn btn btn-circle btn-sm btn-ghost" href="{url}" target="_blank" '
        f'rel="noopener" title="{name}" aria-label="{name}">{_social_svg(name)}</a>'
        for name, url in settings.SOCIALS
    )
    html_block(
        f"""
        <div class="footer-bar">
            <div class="footer-grid">
                <div class="footer-col flex justify-start">
                    <span class="badge badge-sm badge-outline border-secondary/40 bg-secondary/15 text-secondary">v{__version__}</span>
                </div>
                <div class="footer-col flex justify-center">
                    <div class="socials">{socials}</div>
                </div>
                <div class="footer-col flex justify-end text-end">
                    <p>© {settings.COMPANY} · {t['footer_by']}</p>
                </div>
            </div>
        </div>
        """
    )
