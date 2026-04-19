import logging
import requests
from typing import List, Dict, Any, Optional
import config
from utils import retry_on_failure

logger = logging.getLogger(__name__)


class DataManager:
    """Manage user data via Sheety API"""
    
    def __init__(self) -> None:
        """Initialize data manager with API credentials"""
        self.SHEETY_BEARER = config.SHEETY_BEARER
        self.sheety_url = config.SHEETY_BASE_URL
        
        if not self.SHEETY_BEARER:
            logger.warning("SHEETY_BEARER not set in environment")
        
        self.authorization = {
            "Authorization": f"Bearer {self.SHEETY_BEARER}"
        }
        self.users_data: Dict[str, Any] = {}
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def get_destination_data(self) -> List[Dict[str, Any]]:
        """
        Get destination data from Sheety
        
        Returns:
            List of user destination data
        """
        try:
            response = requests.get(
                self.sheety_url, 
                headers=self.authorization,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            self.users_data = data.get("users", [])
            logger.info(f"Retrieved destination data for {len(self.users_data)} users")
            return self.users_data
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get destination data: {str(e)}")
            raise
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def get_user_data(self) -> List[Dict[str, Any]]:
        """
        Get all user data from Sheety
        
        Returns:
            List of user data dictionaries
        """
        try:
            response = requests.get(
                self.sheety_url, 
                headers=self.authorization,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            users = data.get("users", [])
            logger.info(f"Retrieved user data for {len(users)} users")
            return users
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to get user data: {str(e)}")
            raise
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def update_lowest_price(self, row_id: int, new_price: int) -> bool:
        """
        Update lowest price for a destination
        
        Args:
            row_id: Sheety row ID
            new_price: New lowest price
            
        Returns:
            True if successful
        """
        try:
            new_data = {
                "price": {
                    "lowestPrice": new_price
                }
            }
            response = requests.put(
                f"{self.sheety_url}/{row_id}", 
                json=new_data, 
                headers=self.authorization,
                timeout=10
            )
            response.raise_for_status()
            logger.info(f"Updated lowest price for row {row_id}: {new_price}")
            return True
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to update lowest price for row {row_id}: {str(e)}")
            raise
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def update_user_alert(self, row_id: int, alert_sig: str) -> int:
        """
        Update user's last alert signature
        
        Args:
            row_id: Sheety row ID
            alert_sig: Alert signature to store
            
        Returns:
            HTTP status code
        """
        try:
            body = {
                "user": {
                    "lastAlert": alert_sig
                }
            }
            response = requests.put(
                f"{self.sheety_url}/{row_id}", 
                json=body, 
                headers=self.authorization,
                timeout=10
            )
            response.raise_for_status()
            logger.info(f"Updated alert for user row {row_id}")
            return response.status_code
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to update user alert for row {row_id}: {str(e)}")
            raise
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def add_user(self, user_data: Dict[str, Any]) -> bool:
        """
        Add new user to database
        
        Args:
            user_data: User information dictionary
            
        Returns:
            True if successful
        """
        try:
            body = {"user": user_data}
            response = requests.post(
                self.sheety_url, 
                json=body, 
                headers=self.authorization,
                timeout=10
            )
            response.raise_for_status()
            logger.info(f"Added new user: {user_data.get('name', 'Unknown')}")
            return True
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to add user: {str(e)}")
            raise