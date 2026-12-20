"""Static company information and file paths."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT / "static"
FONTS_DIR = STATIC_DIR / "fonts"
CSS_DIR = STATIC_DIR / "css"
IMG_DIR = STATIC_DIR / "img"

ARABIC_FONT = FONTS_DIR / "VIP-Rawy-Regular.otf"
LATIN_FONT = FONTS_DIR / "Comfortaa-latin.woff2"
LATIN_FONT_EXT = FONTS_DIR / "Comfortaa-latin-ext.woff2"
STYLE_SHEET = CSS_DIR / "style.css"
TAILWIND_SHEET = CSS_DIR / "tailwind.css"
LOGO = IMG_DIR / "logo.svg"
BACKGROUND = IMG_DIR / "background.jpg"

MAP_EMBED_URL = (
    "https://www.openstreetmap.org/export/embed.html"
    "?bbox=-5.0150%2C34.0369%2C-4.9910%2C34.0509&layer=mapnik"
    "&marker=34.0439%2C-5.0030"
)
MAP_LINK = "https://www.openstreetmap.org/?mlat=34.0439&mlon=-5.0030#map=17/34.0439/-5.0030"

COMPANY = "AgriLab"
DOMAIN = "agrilab.ma"
ADDRESS = "12 Boulevard d'Egypte - Résidence al mouahidine - Ville Nouvelle - Fès"
PHONES = ["05 35653674", "05 35654267"]
EMAILS = ["admin@agrilab.ma", "info@agrilab.ma"]

LANGS = {
    "Français": "fr",
    "English": "en",
    "العربية": "ar",
}

DEFAULT_LANG = "fr"

SOCIALS = [
    ("WhatsApp", "https://wa.me/212535653674"),
    ("Facebook", "https://www.facebook.com/agrilab.ma"),
    ("Instagram", "https://www.instagram.com/agrilab.ma"),
    ("LinkedIn", "https://www.linkedin.com/company/agrilab-ma"),
    ("YouTube", "https://www.youtube.com/@agrilab"),
    ("Email", "mailto:info@agrilab.ma"),
]

SERVICE_ICONS = [
    "⚗️", "🧪", "🍃", "🌍", "🦠", "🔬", "🎓",
    "🪴", "💧", "🌱", "📊", "🚰", "🌿",
]
