import os
from dotenv import load_dotenv

# Root proyek = folder induk dari folder 'src'
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Muat .env dari root proyek (tidak bergantung pada working directory)
load_dotenv(os.path.join(BASE_DIR, ".env"))


def _get_bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


def _get_int(name: str, default: int) -> int:
    raw = os.getenv(name, "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        raise ValueError(f"{name} harus berupa angka, bukan '{raw}' (cek .env)")


# === Zoom Settings (dari .env) ===
ZOOM_WC_URL = os.getenv("ZOOM_WC_URL", "https://zoom.us/wc/join/{meeting_id}")
MEETING_ID  = os.getenv("MEETING_ID", "").replace(" ", "").strip()
PASSCODE    = os.getenv("PASSCODE", "").strip()

# === Bot Settings (dari .env) ===
BATCH_SIZE    = max(1, _get_int("BATCH_SIZE", 5))
HEADLESS      = _get_bool("HEADLESS", False)
TIMEOUT       = _get_int("TIMEOUT", 30)          # detik, untuk WebDriverWait
JOIN_DURATION = _get_int("JOIN_DURATION", 300)   # detik, lama bot bertahan di meeting

# === Path (absolut, aman dari mana pun dijalankan) ===
CSV_PATH    = os.path.join(BASE_DIR, "data", os.getenv("CSV_FILE", "students.csv"))
LOG_DIR     = os.path.join(BASE_DIR, "logs")
SUCCESS_LOG = os.path.join(LOG_DIR, "success.log")
FAILED_LOG  = os.path.join(LOG_DIR, "failed.log")


def build_join_url() -> str:
    """Bangun URL join dari template ZOOM_WC_URL + MEETING_ID."""
    if not MEETING_ID:
        raise ValueError("MEETING_ID belum diisi di .env")
    return ZOOM_WC_URL.format(meeting_id=MEETING_ID)
