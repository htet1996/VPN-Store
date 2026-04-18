import os
from dotenv import load_dotenv

load_dotenv()

# Bot Config
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_IDS = [int(x.strip()) for x in os.getenv("ADMIN_USER_IDS", "").split(",") if x.strip()]

# Outline API
OUTLINE_API_URL = os.getenv("OUTLINE_API_URL")
OUTLINE_CERT_SHA256 = os.getenv("OUTLINE_CERT_SHA256")

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///vpn_store.db")

# Settings
PENDING_ORDER_MINUTES = int(os.getenv("PENDING_ORDER_MINUTES", 15))
EXPIRE_NOTIFY_HOURS = int(os.getenv("EXPIRE_NOTIFY_HOURS", 24))
FEEDBACK_DAYS = int(os.getenv("FEEDBACK_DAYS", 5))
REFERRAL_DISCOUNT_PERCENT = int(os.getenv("REFERRAL_DISCOUNT_PERCENT", 10))

# VPN Plans
OUTLINE_PLANS = {
    "20GB": {"price": 3000, "bytes": 21474836480},
    "50GB": {"price": 5000, "bytes": 53687091200},
    "100GB": {"price": 8000, "bytes": 107374182400},
    "Unlimited": {"price": 15000, "bytes": None, "duration_days": 30}
}

HIDDIFY_PLANS = {
    "1month": {"price": 5000, "duration_days": 30},
    "3months": {"price": 14000, "duration_days": 90},
    "6months": {"price": 27000, "duration_days": 180},
    "1year": {"price": 50000, "duration_days": 365}
}