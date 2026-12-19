"""Small reusable HTML blocks (cards, grids) built with daisyUI + Tailwind classes."""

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
            '<div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60 hover:-translate-y-1 hover:shadow-xl transition-all duration-200">'
            '<div class="card-body text-start p-6">'
            f'<div class="feat-icon">{icon}</div>'
            f'<h3 class="card-title text-base font-bold text-neutral m-0">{name}</h3>'
            f'<p class="text-sm text-base-content/65 leading-relaxed m-0">{desc}</p>'
            "</div></div>"
        )
    return f'<div class="grid grid-cols-1 md:grid-cols-3 gap-5">{cards}</div>'


def services_grid(services: list) -> str:
    cards = "".join(
        '<div class="card bg-base-100 shadow-sm rounded-2xl border border-base-300/60 h-full hover:-translate-y-1 hover:shadow-xl hover:border-primary/40 transition-all duration-200">'
        '<div class="card-body text-start p-5">'
        f'<div class="feat-icon feat-icon-sm">{settings.SERVICE_ICONS[i % len(settings.SERVICE_ICONS)]}</div>'
        f'<h4 class="text-base font-bold text-neutral mb-1">{name}</h4>'
        f'<p class="text-sm text-base-content/65 leading-relaxed m-0">{desc}</p>'
        "</div></div>"
        for i, (name, desc) in enumerate(services)
    )
    return f'<div class="grid grid-cols-1 md:grid-cols-3 gap-5">{cards}</div>'


def _why_item(item: str) -> str:
    return (
        '<div class="flex gap-3 items-start bg-base-100 border border-base-300/60 rounded-2xl p-4 shadow-sm text-start">'
        f'<div class="why-check">✓</div><span class="text-[0.92rem] leading-relaxed text-base-content">{item}</span>'
        "</div>"
    )


def why_grid(items: list) -> str:
    cards = "".join(_why_item(item) for item in items)
    return f'<div class="grid grid-cols-1 md:grid-cols-3 gap-4">{cards}</div>'


def why_stack(items: list) -> str:
    return '<div class="flex flex-col gap-3 mt-3">' + "".join(_why_item(i) for i in items) + "</div>"


def stats_grid(items: list) -> str:
    cards = "".join(
        '<div class="stat place-items-center py-6">'
        f'<div class="stat-value text-4xl font-bold bg-gradient-to-br from-primary to-lime-600 bg-clip-text text-transparent">{value}</div>'
        f'<div class="stat-title text-base-content/60 font-semibold mt-1">{label}</div>'
        "</div>"
        for value, label in items
    )
    return f'<div class="stats stats-vertical md:stats-horizontal w-full bg-base-100 shadow-md rounded-2xl border border-base-300/60 mt-5">{cards}</div>'


def quotes_grid(testimonials: list) -> str:
    cards = ""
    for quote, name, role in testimonials:
        initial = name.strip()[0].upper()
        cards += (
            '<div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60 h-full">'
            '<div class="card-body text-start justify-between p-6">'
            f'<div><div class="text-amber-500 tracking-widest mb-2">★★★★★</div>'
            f'<p class="text-[0.93rem] leading-relaxed text-base-content m-0 mb-5">“{quote}”</p></div>'
            '<div class="flex items-center gap-3">'
            f'<div class="avatar placeholder"><div class="bg-gradient-to-br from-primary to-neutral text-primary-content w-10 rounded-full"><span class="font-bold">{initial}</span></div></div>'
            f'<div><div class="font-bold text-sm text-neutral">{name}</div>'
            f'<div class="text-xs text-base-content/60">{role}</div></div>'
            "</div></div></div>"
        )
    return f'<div class="grid grid-cols-1 md:grid-cols-3 gap-5">{cards}</div>'


def partners_chips(partners: list) -> str:
    chips = "".join(
        f'<span class="badge badge-lg bg-base-100 border border-base-300 text-neutral shadow-sm px-4 py-3 font-semibold capitalize">{p.replace("_", " ").replace("-", " ")}</span>'
        for p in partners
    )
    return f'<div class="flex flex-wrap gap-2.5">{chips}</div>'


def news_grid(items: list) -> str:
    cards = "".join(
        '<div class="card bg-base-100 shadow-md rounded-2xl border border-base-300/60 h-full">'
        '<div class="card-body text-start gap-2 p-6">'
        f'<span class="badge badge-primary badge-outline badge-sm font-bold uppercase tracking-wide self-start">{cat}</span>'
        f'<div class="text-xs text-base-content/60 font-semibold">🗓 {date}</div>'
        f'<h4 class="text-[0.98rem] font-bold text-neutral leading-snug m-0">{title}</h4>'
        "</div></div>"
        for date, cat, title in items
    )
    return f'<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">{cards}</div>'
