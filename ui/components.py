"""Small reusable HTML blocks (cards, grids)."""

from core import settings


FEATURE_ICONS = ["💧", "📈", "🔬"]


def features_grid(features: list) -> str:
    cards = ""
    for i, item in enumerate(features):
        if len(item) == 3:
            icon, name, desc = item
        else:
            name, desc = item
            icon = FEATURE_ICONS[i % len(FEATURE_ICONS)]
        cards += (
            f'<div class="feat"><div class="feat-icon">{icon}</div>'
            f"<h3>{name}</h3><p>{desc}</p></div>"
        )
    return f'<div class="grid grid-3">{cards}</div>'


def services_grid(services: list) -> str:
    cards = "".join(
        f'<div class="svc"><div class="svc-ico">'
        f"{settings.SERVICE_ICONS[i % len(settings.SERVICE_ICONS)]}</div>"
        f"<h4>{name}</h4><p>{desc}</p></div>"
        for i, (name, desc) in enumerate(services)
    )
    return f'<div class="grid grid-3">{cards}</div>'


def why_grid(items: list) -> str:
    cards = "".join(
        f'<div class="why-item"><div class="why-check">✓</div><span>{item}</span></div>'
        for item in items
    )
    return f'<div class="grid grid-3">{cards}</div>'


def why_stack(items: list) -> str:
    return '<div class="stack">' + "".join(
        f'<div class="why-item"><div class="why-check">✓</div><span>{item}</span></div>'
        for item in items
    ) + "</div>"


def stats_grid(items: list) -> str:
    cards = "".join(
        f'<div class="stat"><div class="stat-val">{value}</div>'
        f'<div class="stat-lbl">{label}</div></div>'
        for value, label in items
    )
    return f'<div class="grid grid-3 stat-row">{cards}</div>'


def quotes_grid(testimonials: list) -> str:
    cards = ""
    for quote, name, role in testimonials:
        initial = name.strip()[0].upper()
        cards += (
            f'<div class="quote"><div><div class="quote-stars">★★★★★</div>'
            f"<p>“{quote}”</p></div>"
            f'<div class="quote-author"><div class="avatar">{initial}</div>'
            f'<div><div class="quote-name">{name}</div>'
            f'<div class="quote-role">{role}</div></div></div></div>'
        )
    return f'<div class="grid grid-3">{cards}</div>'


def partners_chips(partners: list) -> str:
    chips = "".join(
        f'<span class="chip">{p.replace("_", " ").replace("-", " ")}</span>'
        for p in partners
    )
    return f'<div class="chips">{chips}</div>'


def news_grid(items: list) -> str:
    cards = "".join(
        f'<div class="news"><div><span class="news-cat">{cat}</span></div>'
        f'<div class="news-date">🗓 {date}</div><h4>{title}</h4></div>'
        for date, cat, title in items
    )
    return f'<div class="grid grid-4">{cards}</div>'
