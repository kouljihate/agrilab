"""Page renderers. Each function draws one page of the site."""

import streamlit as st

from core import settings
from core.html import html_block
from ui import components as c
from ui.layout import cta, link, section


def _html(markup: str) -> None:
    html_block(markup)


def render_home(lang: str, t: dict) -> None:
    strong = t["hero_strong"]
    strong_html = f'<p class="hero-strong">{strong}</p>' if strong else ""
    _html(
        f"""
        <div class="hero">
            <div class="hero-badge">🌱 {t['hero_badge']}</div>
            <h1>{t['hero_title']}</h1>
            <p>{t['hero_sub']}</p>
            {strong_html}
            <div class="hero-cta">
                <a class="btn btn-primary" href="{link(1, lang)}" target="_self">{t['hero_cta']} →</a>
                <a class="btn btn-ghost" href="{link(3, lang)}" target="_self">{t['hero_cta2']}</a>
            </div>
        </div>
        """
    )
    _html(c.features_grid(t["features"]))
    section(
        f"{t['expertise_title']} · {t['engagement_title']}",
        t["change_title"],
        t["change_text"],
    )
    _html(
        f"""
        <div class="grid grid-2">
            <div class="panel">
                <h3>🏆 {t['expertise_title']}</h3>
                <p>{t['expertise_text']}</p>
            </div>
            <div class="panel panel-accent">
                <h3>🌍 {t['engagement_title']}</h3>
                <p>{t['engagement_text']}</p>
            </div>
        </div>
        """
    )
    _html(
        c.stats_grid(
            [
                (f"{t['years_val']}+", t["years"]),
                ("✔", t["analyses_complete"]),
                ("✔", t["interpretation"]),
            ]
        )
    )
    action = (
        f'<a class="btn btn-solid" href="{link(1, lang)}" target="_self">'
        f"{t['hero_cta']} →</a>"
    )
    section(t["nav"][1], t["services_title"], t["services_intro"], action)
    _html(c.services_grid(t["services"]))
    section(settings.COMPANY, t["why_title"])
    _html(c.why_grid(t["why_items"]))
    section(t["why_title"], t["testimonials_title"])
    _html(c.quotes_grid(t["testimonials"]))
    section(settings.COMPANY, t["partners_title"])
    _html(c.partners_chips(t["partners"]))
    section(t["news_title"], t["news_title"], t["news_intro"])
    _html(c.news_grid(t["news_items"]))
    cta(t, lang)


def render_services(lang: str, t: dict) -> None:
    section(settings.COMPANY, t["services_page_title"], t["services_intro"])
    _html(c.services_grid(t["services"]))
    cta(t, lang)


def render_approach(lang: str, t: dict) -> None:
    _html(
        f"""
        <div class="hero small">
            <div class="hero-badge">🌿 {t['approach_title']}</div>
            <h1>{t['approach_title']}</h1>
            <p>{t['approach_intro']}</p>
        </div>
        """
    )
    _html(
        f"""
        <div class="grid grid-2">
            <div class="panel">
                <h3>🤝 {t['support_title']}</h3>
                <p>{t['support_text']}</p>
            </div>
            <div class="panel panel-accent">
                <h3>🎯 {t['purpose_title']}</h3>
                {c.why_stack(t['purpose_items'])}
            </div>
        </div>
        """
    )
    cta(t, lang)


def render_contact(lang: str, t: dict) -> None:
    section(t["contact_title"], t["contact_title"], t["contact_sub"])

    def row(icon: str, label: str, value: str) -> str:
        return (
            f'<div class="contact-row"><div class="contact-ico">{icon}</div>'
            f'<div><div class="contact-lbl">{label}</div>'
            f'<div class="contact-val">{value}</div></div></div>'
        )

    left, right = st.columns([1, 1.15], gap="large")
    with left:
        _html(
            '<div class="contact-card">'
            + row("📍", t["lbl_address"], settings.ADDRESS)
            + row("📞", t["lbl_phone"], " / ".join(settings.PHONES))
            + row("✉️", t["lbl_email"], " / ".join(settings.EMAILS))
            + row("🌐", t["lbl_web"], settings.DOMAIN)
            + "</div>"
        )
    with right:
        with st.container(border=True):
            st.markdown(f"#### {t['send_title']}")
            with st.form("contact"):
                st.text_input(t["name"])
                st.text_input(t["email"])
                st.text_area(t["message"], height=140)
                submitted = st.form_submit_button(t["send"])
                if submitted:
                    st.success(t["success"])
