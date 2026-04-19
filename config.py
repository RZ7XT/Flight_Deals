"""
Configuration and constants for Flight Deals Bot
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
ENV_PATH = Path(__file__).parent.parent / ".env.txt"
load_dotenv(ENV_PATH)

# ============== API KEYS ==============
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY", "")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_BOT_CHAT_ID = os.getenv("TELEGRAM_BOT_CHAT_ID", "")
SHEETY_BEARER = os.getenv("FD_SHEETY_BEARER", "")

# ============== FLIGHT SEARCH ==============
ORIGIN_CITY_CODE = "AMM"  # Default origin (Amman)
DEFAULT_CURRENCY = "JOD"
SEARCH_RANGE_DAYS = 14
MIN_TARGET_PRICE = 50
MAX_TARGET_PRICE = 1000
MAX_CITIES_PER_USER = 3
MAX_CITIES_PER_ADMIN = 7

# ============== API ENDPOINTS ==============
SHEETY_BASE_URL = "https://api.sheety.co/ad3d56f727b1cc13a3c5387c56d7f9e5/copyOfFlightDeals/users"
TELEGRAM_API_BASE = "https://api.telegram.org"

# ============== RETRY LOGIC ==============
MAX_RETRIES = 3
RETRY_DELAY = 2  # seconds

# ============== CACHE ==============
CACHE_EXPIRE_HOURS = 12

# ============== VALIDATION ==============
IATA_CODE_LENGTH = 3
VALID_IATA_PATTERN = r'^[A-Z]{3}$'

# ============== LOGGING ==============
LOG_LEVEL = "INFO"
LOG_FILE = "flight_deals.log"
