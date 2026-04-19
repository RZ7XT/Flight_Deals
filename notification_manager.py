import logging
import requests
from typing import Dict, Any, Optional
import config
from utils import url_encode_message, retry_on_failure

logger = logging.getLogger(__name__)


class NotificationManager:
    """Send notifications via Telegram"""
    
    def __init__(self) -> None:
        """Initialize notification manager with Telegram credentials"""
        self.BOT_TOKEN = config.TELEGRAM_BOT_TOKEN
        self.BOT_CHAT_ID = config.TELEGRAM_BOT_CHAT_ID
        
        if not self.BOT_TOKEN:
            logger.warning("TELEGRAM_BOT_TOKEN not set in environment")
        if not self.BOT_CHAT_ID:
            logger.warning("TELEGRAM_BOT_CHAT_ID not set in environment")
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def send_telegram_message(self, message: str, chat_id: str) -> Optional[Dict[str, Any]]:
        """
        Send message via Telegram bot
        
        Args:
            message: Message text (supports markdown)
            chat_id: Telegram chat ID
            
        Returns:
            Response JSON or None on error
        """
        try:
            # URL encode the message to handle special characters
            encoded_message = url_encode_message(message)
            url = (
                f"{config.TELEGRAM_API_BASE}/bot{self.BOT_TOKEN}/sendMessage"
                f"?chat_id={chat_id}&text={encoded_message}&parse_mode=Markdown"
            )
            
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            logger.info(f"Message sent to chat {chat_id}")
            return response.json()
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to send Telegram message to {chat_id}: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error sending message: {str(e)}")
            raise
    
    def send_admin_notification(self, message: str) -> Optional[Dict[str, Any]]:
        """
        Send message to admin chat
        
        Args:
            message: Message text
            
        Returns:
            Response JSON or None on error
        """
        try:
            return self.send_telegram_message(message, self.BOT_CHAT_ID)
        except Exception as e:
            logger.error(f"Failed to send admin notification: {str(e)}")
            return None