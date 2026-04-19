"""
Utility functions for Flight Deals Bot
"""
import logging
import re
import time
from functools import wraps
from typing import Any, Callable
from urllib.parse import quote
import config

# ============== LOGGING SETUP ==============
def setup_logger(name: str) -> logging.Logger:
    """Setup logger with console and file handlers"""
    logger = logging.getLogger(name)
    logger.setLevel(config.LOG_LEVEL)
    
    # File handler
    file_handler = logging.FileHandler(config.LOG_FILE)
    file_handler.setLevel(config.LOG_LEVEL)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(config.LOG_LEVEL)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
    
    return logger

# ============== RETRY DECORATOR ==============
def retry_on_failure(max_retries: int = config.MAX_RETRIES, delay: int = config.RETRY_DELAY) -> Callable:
    """Decorator to retry function on failure"""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            logger = logging.getLogger(__name__)
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt < max_retries - 1:
                        logger.warning(f"{func.__name__} failed (attempt {attempt + 1}/{max_retries}): {str(e)}")
                        time.sleep(delay)
                    else:
                        logger.error(f"{func.__name__} failed after {max_retries} attempts: {str(e)}")
                        raise
        return wrapper
    return decorator

# ============== INPUT VALIDATION ==============
def validate_iata_code(code: str) -> bool:
    """Validate IATA airport code (3 uppercase letters)"""
    if not code or not isinstance(code, str):
        return False
    pattern = re.compile(config.VALID_IATA_PATTERN)
    return bool(pattern.match(code.strip().upper()))

def validate_price(price: Any) -> bool:
    """Validate target price"""
    try:
        price_int = int(price)
        return config.MIN_TARGET_PRICE <= price_int <= config.MAX_TARGET_PRICE
    except (ValueError, TypeError):
        return False

def validate_cities_list(cities: list) -> tuple[bool, list]:
    """Validate and clean list of IATA codes"""
    if not cities:
        return False, []
    
    valid_cities = []
    for city in cities:
        if validate_iata_code(city):
            valid_cities.append(city.strip().upper())
    
    return len(valid_cities) > 0, valid_cities

# ============== MESSAGE FORMATTING ==============
def url_encode_message(message: str) -> str:
    """URL-encode message for Telegram API"""
    return quote(message)

def format_flight_alert(city_code: str, price: int, target_price: int) -> str:
    """Format flight alert message"""
    discount_pct = round((1 - price / target_price) * 100)
    return f"✈️ NEW DEAL FOUND!\n\n🎯 Destination: {city_code}\n💰 Price: {price} JOD\n💵 Target: {target_price} JOD\n🎉 Savings: {discount_pct}%"

def format_help_message() -> str:
    """Format help message"""
    return """🤖 *Flight Deals Bot Help*

Available Commands:
/start - Register for flight alerts
/status - View your current subscriptions
/help - Show this help message
/unsubscribe - Stop receiving alerts

How it works:
1️⃣ Send /start and enter 3 destination cities
2️⃣ Set your target price
3️⃣ We'll monitor prices daily
4️⃣ Get alerts when prices drop below target!

Tips:
• Use IATA codes (LON, PAR, DXB, etc.)
• Target price should be 50-1000 JOD
• Prices checked daily at 09:00 AM

Questions? Contact @admin"""

def format_status_message(cities: list, target_price) -> str:
    """Format status message"""
    cities_str = ", ".join(cities) if cities else "None"
    # Handle both int and str for target_price
    price_str = str(target_price) if target_price else "Not set"
    return f"📊 *Your Flight Deal Status*\n\n🎯 Watching Cities: {cities_str}\n💰 Target Price: {price_str} JOD\n✅ Status: Active"

# ============== ERROR MESSAGES ==============
ERROR_MESSAGES = {
    "invalid_cities": "❌ Invalid cities. Please use 3-letter IATA codes (e.g., LON, PAR, TYO)",
    "invalid_price": f"❌ Invalid price. Please enter a number between {config.MIN_TARGET_PRICE}-{config.MAX_TARGET_PRICE} JOD",
    "api_error": "❌ API error. Please try again later.",
    "database_error": "❌ Database error. Please try again or contact support.",
    "telegram_error": "❌ Unable to send message. Please check your connection.",
    "no_flights": "❌ No flights found for this route.",
}

logger = setup_logger(__name__)
