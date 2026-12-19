"""Static company information and file paths."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC_DIR = ROOT / "static"
FONTS_DIR = STATIC_DIR / "fonts"
CSS_DIR = STATIC_DIR / "css"
IMG_DIR = STATIC_DIR / "img"

ARABIC_FONT = FONTS_DIR / "VIP-Rawy-Regular.otf"
STYLE_SHEET = CSS_DIR / "style.css"
LOGO = IMG_DIR / "logo.svg"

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

SERVICE_ICONS = [
    "⚗️", "🧪", "🍃", "🌍", "🦠", "🔬", "🎓",
    "🪴", "💧", "🌱", "📊", "🚰", "🌿",
]
