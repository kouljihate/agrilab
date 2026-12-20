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
        <div class="ab-hero">
            <div class="badge badge-lg hero-badge">🌱 {t['hero_badge']}</div>
            <h1>{t['hero_title']}</h1>
            <p>{t['hero_sub']}</p>
            {strong_html}
            <div class="hero-cta flex gap-3 mt-6 flex-wrap">
                <a class="btn btn-secondary rounded-full px-7 shadow-lg" href="{link(1, lang)}" target="_self">{t['hero_cta']} →</a>
                <a class="btn btn-ghost hero-btn-ghost rounded-full px-6" href="{link(3, lang)}" target="_self">{t['hero_cta2']}</a>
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
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60">
                <div class="card-body text-start p-7">
                    <h3 class="card-title text-lg font-bold text-neutral m-0 mb-2">🏆 {t['expertise_title']}</h3>
                    <p class="text-[0.93rem] leading-relaxed text-base-content/70 m-0">{t['expertise_text']}</p>
                </div>
            </div>
            <div class="card bg-gradient-to-br from-green-50 to-lime-100 shadow-md rounded-2xl border border-primary/20">
                <div class="card-body text-start p-7">
                    <h3 class="card-title text-lg font-bold text-neutral m-0 mb-2">🌍 {t['engagement_title']}</h3>
                    <p class="text-[0.93rem] leading-relaxed text-base-content/70 m-0">{t['engagement_text']}</p>
                </div>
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
        f'<a class="btn btn-primary rounded-full px-6 shadow-md" href="{link(1, lang)}" target="_self">'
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
        <div class="ab-hero ab-hero-sm">
            <div class="badge badge-lg hero-badge">🌿 {t['approach_title']}</div>
            <h1>{t['approach_title']}</h1>
            <p>{t['approach_intro']}</p>
        </div>
        """
    )
    _html(
        f"""
        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
            <div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60">
                <div class="card-body text-start p-7">
                    <h3 class="card-title text-lg font-bold text-neutral m-0 mb-2">🤝 {t['support_title']}</h3>
                    <p class="text-[0.93rem] leading-relaxed text-base-content/70 m-0">{t['support_text']}</p>
                </div>
            </div>
            <div class="card bg-gradient-to-br from-green-50 to-lime-100 shadow-md rounded-2xl border border-primary/20">
                <div class="card-body text-start p-7">
                    <h3 class="card-title text-lg font-bold text-neutral m-0 mb-1">🎯 {t['purpose_title']}</h3>
                    {c.why_stack(t['purpose_items'])}
                </div>
            </div>
        </div>
        """
    )
    cta(t, lang)


def render_contact(lang: str, t: dict) -> None:
    section(t["contact_title"], t["contact_title"], t["contact_sub"])

    def row(icon: str, label: str, value: str) -> str:
        return (
            '<div class="contact-row">'
            f'<div class="contact-ico">{icon}</div>'
            f'<div><div class="contact-lbl">{label}</div>'
            f'<div class="contact-val">{value}</div></div></div>'
        )

    left, right = st.columns([1, 1.15], gap="large")
    with left:
        _html(
            '<div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60">'
            '<div class="card-body text-start p-7">'
            + row("📍", t["lbl_address"], settings.ADDRESS)
            + row("📞", t["lbl_phone"], " / ".join(settings.PHONES))
            + row("✉️", t["lbl_email"], " / ".join(settings.EMAILS))
            + row("🌐", t["lbl_web"], settings.DOMAIN)
            + "</div></div>"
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
    _html(
        '<div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60 mt-5">'
        '<div class="card-body text-start p-5">'
        f'<h4 class="text-base font-bold mb-3">🗺️ {t["map_title"]}</h4>'
        f'<div class="map-wrap"><iframe src="{settings.MAP_EMBED_URL}" loading="lazy" '
        f'title="{t["map_title"]}" referrerpolicy="no-referrer-when-downgrade"></iframe></div>'
        f'<a class="btn btn-sm btn-outline btn-primary rounded-full mt-3 self-start" '
        f'href="{settings.MAP_LINK}" target="_blank" rel="noopener">{t["map_open"]} ↗</a>'
        "</div></div>"
    )


def render_devis(lang: str, t: dict) -> None:
    section(t["devis_title"], t["devis_title"], t["devis_sub"])
    with st.container(border=True, key="devis_card"):
        st.markdown(f"#### {t['devis_title']}")
        with st.form("devis"):
            col_name, col_email, col_phone = st.columns(3)
            with col_name:
                st.text_input(t["name"])
            with col_email:
                st.text_input(t["email"])
            with col_phone:
                st.text_input(t["devis_phone"])
            services = [s[0] for s in t["services"]]
            st.selectbox(t["devis_service"], services)
            st.text_area(t["devis_details"], height=140)
            submitted = st.form_submit_button(t["devis_send"])
            if submitted:
                st.success(t["devis_success"])
