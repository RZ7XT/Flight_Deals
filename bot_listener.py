import logging
import telebot
import config
from data_manager import DataManager
from utils import (
    setup_logger, validate_iata_code, validate_price, 
    validate_cities_list, format_help_message, format_status_message,
    ERROR_MESSAGES
)

# Setup logging
logger = setup_logger(__name__)

# Initialize bot
bot = telebot.TeleBot(config.TELEGRAM_BOT_TOKEN)
data_manager = DataManager()

# User state dictionary (in-memory)
user_dict = {}


# ============== HELP COMMAND ==============
@bot.message_handler(commands=['help'])
def help_command(message: telebot.types.Message) -> None:
    """Send help message to user"""
    try:
        help_text = format_help_message()
        bot.send_message(message.chat.id, help_text, parse_mode="Markdown")
        logger.info(f"Help command requested by user {message.chat.id}")
    except Exception as e:
        logger.error(f"Error sending help message: {str(e)}")
        bot.send_message(message.chat.id, "❌ Error sending help message")


# ============== STATUS COMMAND ==============
@bot.message_handler(commands=['status'])
def status_command(message: telebot.types.Message) -> None:
    """Show user's current subscriptions"""
    try:
        chat_id = message.chat.id
        
        if chat_id in user_dict and "cities" in user_dict[chat_id]:
            cities = user_dict[chat_id]["cities"]
            target = user_dict[chat_id].get("target_price", 0)
            # Ensure target_price is an integer
            try:
                target = int(target) if target else 0
            except (ValueError, TypeError):
                target = 0
            status_text = format_status_message(cities, target)
            bot.send_message(chat_id, status_text, parse_mode="Markdown")
        else:
            bot.send_message(
                chat_id, 
                "❌ No active subscription. Send /start to register!"
            )
        logger.info(f"Status command requested by user {chat_id}")
    except Exception as e:
        logger.error(f"Error showing status: {str(e)}")
        bot.send_message(message.chat.id, "❌ Error retrieving status")


# ============== START COMMAND ==============
@bot.message_handler(commands=['start'])
def start(message: telebot.types.Message) -> None:
    """Start bot and ask for cities"""
    try:
        chat_id = message.chat.id
        logger.info(f"User {chat_id} started the bot")
        
        msg = bot.send_message(
            chat_id,
            "✈️ Welcome to Flight Deals Bot!\n\n"
            "Send 3 destination cities as IATA codes (e.g., LON, PAR, DXB):\n\n"
            "_Example: LON, PAR, TYO_",
            parse_mode="Markdown"
        )
        bot.register_next_step_handler(msg, process_cities_step)
    except Exception as e:
        logger.error(f"Error in start command: {str(e)}")
        bot.send_message(message.chat.id, "❌ An error occurred. Please try again.")


# ============== PROCESS CITIES ==============
def process_cities_step(message: telebot.types.Message) -> None:
    """Process cities input with validation"""
    try:
        chat_id = message.chat.id
        text = message.text
        
        # Validate message has text
        if not text or not isinstance(text, str):
            logger.warning(f"User {chat_id} sent non-text message")
            msg = bot.send_message(chat_id, "Please send your cities as text, separated by commas.")
            bot.register_next_step_handler(msg, process_cities_step)
            return
        
        # Check for commands
        if text.startswith('/'):
            logger.warning(f"User {chat_id} sent command during city entry")
            return
        
        # Parse cities
        cities = [city.strip().upper() for city in text.split(",")]
        
        # Validate cities
        valid, cleaned_cities = validate_cities_list(cities)
        
        if not valid or len(cleaned_cities) == 0:
            logger.warning(f"Invalid cities entered by user {chat_id}: {cities}")
            msg = bot.send_message(chat_id, ERROR_MESSAGES["invalid_cities"])
            bot.register_next_step_handler(msg, process_cities_step)
            return
        
        # Limit to 3 cities for regular users
        cleaned_cities = cleaned_cities[:3]
        user_dict[chat_id] = {"cities": cleaned_cities}
        
        logger.info(f"User {chat_id} entered cities: {cleaned_cities}")
        
        msg = bot.send_message(
            chat_id,
            f"✅ Great! You selected: {', '.join(cleaned_cities)}\n\n"
            f"Now, what is your target price? (50-1000 JOD)\n"
            f"_Example: 250_",
            parse_mode="Markdown"
        )
        bot.register_next_step_handler(msg, process_price_step)
        
    except Exception as e:
        logger.error(f"Error processing cities: {str(e)}")
        bot.send_message(message.chat.id, "❌ Error processing cities. Please try again.")


# ============== PROCESS PRICE ==============
def process_price_step(message: telebot.types.Message) -> None:
    """Process price input with validation and save to database"""
    try:
        chat_id = message.chat.id
        text = message.text
        
        # Validate message has text
        if not text or not isinstance(text, str):
            logger.warning(f"User {chat_id} sent non-text message for price")
            msg = bot.send_message(chat_id, "Please send your target price as a number.")
            bot.register_next_step_handler(msg, process_price_step)
            return
        
        # Validate price
        if not validate_price(text):
            logger.warning(f"Invalid price entered by user {chat_id}: {text}")
            msg = bot.send_message(chat_id, ERROR_MESSAGES["invalid_price"])
            bot.register_next_step_handler(msg, process_price_step)
            return
        
        # Validate user state exists
        if chat_id not in user_dict or "cities" not in user_dict[chat_id]:
            logger.error(f"User {chat_id} state not found in dictionary")
            msg = bot.send_message(chat_id, "❌ Session expired. Please /start again.")
            bot.register_next_step_handler(msg, start)
            return
        
        target_price = int(text)
        cities = user_dict[chat_id]["cities"]
        
        # Prepare user data for database
        sheety_data = {
            "user": {
                "name": message.from_user.first_name or "User",
                "chatId": str(chat_id),
                "city1": cities[0] if len(cities) > 0 else "",
                "city2": cities[1] if len(cities) > 1 else "",
                "city3": cities[2] if len(cities) > 2 else "",
                "targetPrice": target_price,
                "lastAlert": ""
            }
        }
        
        # Save to database
        try:
            data_manager.add_user(sheety_data["user"])
            logger.info(f"User {chat_id} registered with cities {cities} and target {target_price}")
            
            bot.send_message(
                chat_id,
                f"✅ All set!\n\n"
                f"📍 Watching: {', '.join(cities)}\n"
                f"💰 Target Price: {target_price} JOD\n\n"
                f"I'll send you alerts when prices drop below your target!\n\n"
                f"Commands:\n"
                f"/status - View your subscriptions\n"
                f"/help - Get help\n"
                f"/unsubscribe - Stop alerts",
                parse_mode="Markdown"
            )
            user_dict[chat_id]["target_price"] = target_price
            
        except Exception as db_error:
            logger.error(f"Database error saving user {chat_id}: {str(db_error)}")
            bot.send_message(chat_id, ERROR_MESSAGES["database_error"])
    
    except Exception as e:
        logger.error(f"Error processing price: {str(e)}")
        bot.send_message(message.chat.id, "❌ An error occurred. Please try again.")


# ============== UNSUBSCRIBE COMMAND ==============
@bot.message_handler(commands=['unsubscribe'])
def unsubscribe(message: telebot.types.Message) -> None:
    """Handle unsubscribe request"""
    try:
        chat_id = message.chat.id
        logger.info(f"Unsubscribe request from user {chat_id}")
        bot.send_message(
            chat_id,
            "⚠️ Unsubscribe feature coming soon!\n\n"
            "For now, please contact the admin.\n\n"
            f"Admin: @admin",
            parse_mode="Markdown"
        )
    except Exception as e:
        logger.error(f"Error handling unsubscribe: {str(e)}")


# ============== ERROR HANDLER ==============
@bot.message_handler(func=lambda message: True)
def default_handler(message: telebot.types.Message) -> None:
    """Handle unknown messages"""
    try:
        bot.send_message(
            message.chat.id,
            "❓ I didn't understand that.\n\n"
            "Try /start, /help, or /status",
            parse_mode="Markdown"
        )
        logger.info(f"Unknown command from user {message.chat.id}: {message.text}")
    except Exception as e:
        logger.error(f"Error in default handler: {str(e)}")


# ============== START BOT ==============
if __name__ == "__main__":
    logger.info("🤖 Flight Deals Bot is starting...")
    try:
        bot.infinity_polling()
    except Exception as e:
        logger.critical(f"Critical error in bot: {str(e)}")
    finally:
        logger.info("Bot stopped")