import logging
import os
from datetime import datetime, timedelta
from typing import Set, Dict, List, Any, Optional
import config
from data_manager import DataManager
from flight_search import FlightSearch
from flight_data import find_cheapest_flight, FlightData
from notification_manager import NotificationManager
from utils import (
    setup_logger, format_flight_alert, format_help_message
)

# Setup logging
logger = setup_logger(__name__)

# Initialize managers
notification_manager = NotificationManager()
data_manager = DataManager()
flight_search = FlightSearch()

# Get admin ID
ADMIN_ID = config.TELEGRAM_BOT_CHAT_ID


def setup_dates() -> tuple[datetime.date, datetime.date, datetime.date]:
    """Setup dates for flight search"""
    today = datetime.today().date()
    tomorrow = today + timedelta(days=1)
    two_weeks_from_today = today + timedelta(days=config.SEARCH_RANGE_DAYS)
    return today, tomorrow, two_weeks_from_today


def get_unique_cities(user_data: List[Dict[str, Any]]) -> Set[str]:
    """Extract and deduplicate all requested cities"""
    all_requested_cities: Set[str] = set()
    
    for user in user_data:
        user_id = str(user.get("chatId", ""))
        city_keys = [f"city{i}" for i in range(1, 8)]
        
        user_cities = [user.get(k) for k in city_keys if user.get(k)]
        
        # Limit non-admins to MAX_CITIES_PER_USER
        if user_id != ADMIN_ID:
            user_cities = user_cities[:config.MAX_CITIES_PER_USER]
        else:
            user_cities = user_cities[:config.MAX_CITIES_PER_ADMIN]
        
        for city in user_cities:
            if city:
                all_requested_cities.add(city.strip().upper())
    
    return all_requested_cities


def search_flights(
    cities: Set[str], 
    tomorrow: datetime.date, 
    two_weeks_from_today: datetime.date
) -> Dict[str, Optional[FlightData]]:
    """Search flights for all unique cities"""
    global_flight_results: Dict[str, Optional[FlightData]] = {}
    
    logger.info(f"Starting global flight search for {len(cities)} unique cities")
    print(f"--- Searching {len(cities)} cities for flights ---")
    
    for city in cities:
        try:
            logger.info(f"API CALL: Searching {config.ORIGIN_CITY_CODE} -> {city}")
            print(f"🔍 Searching {config.ORIGIN_CITY_CODE} -> {city}")
            
            raw_data = flight_search.check_flights(
                config.ORIGIN_CITY_CODE, 
                city, 
                tomorrow, 
                two_weeks_from_today
            )
            
            cheapest_flight = find_cheapest_flight(raw_data, str(two_weeks_from_today))
            global_flight_results[city] = cheapest_flight
            
            if cheapest_flight.price != "N/A":
                print(f"✅ {city}: {cheapest_flight.price} JOD")
                logger.info(f"Found flight to {city}: {cheapest_flight.price} JOD")
            else:
                print(f"❌ {city}: No flights found")
                logger.warning(f"No flights found for {city}")
        
        except Exception as e:
            logger.error(f"Error searching flights for {city}: {str(e)}")
            global_flight_results[city] = None
            print(f"⚠️ Error searching {city}: {str(e)}")
    
    return global_flight_results


def parse_alert_memory(memory_string: str) -> List[str]:
    """Parse alert memory from string format"""
    if not memory_string:
        return []
    return [item.strip() for item in memory_string.split(",") if item.strip()]


def process_user_alerts(
    user: Dict[str, Any], 
    user_id: str,
    row_id: int,
    u_name: str,
    u_target: int,
    global_flight_results: Dict[str, Optional[FlightData]]
) -> None:
    """Process and send alerts for a single user"""
    try:
        # Get existing alert memory
        memory_string = str(user.get("lastAlert", ""))
        alerted_list = parse_alert_memory(memory_string)
        
        # Check each city
        for i in range(1, 8):
            if user_id != ADMIN_ID and i > config.MAX_CITIES_PER_USER:
                break
            
            city_code = user.get(f"city{i}")
            
            if not city_code:
                continue
            
            city_code = city_code.strip().upper()
            flight = global_flight_results.get(city_code)
            
            if flight and flight.price != "N/A":
                try:
                    price_int = int(flight.price)
                except (ValueError, TypeError):
                    logger.warning(f"Invalid price for {city_code}: {flight.price}")
                    continue
                
                if price_int < u_target:
                    signature = f"{city_code}-{flight.price}"
                    
                    # Check if already alerted
                    if signature not in alerted_list:
                        logger.info(f"New deal for {u_name}: {signature}")
                        print(f"✉️ Alert: {u_name} -> {signature}")
                        
                        try:
                            msg = format_flight_alert(city_code, price_int, u_target)
                            notification_manager.send_telegram_message(msg, user_id)
                            
                            # Update memory
                            alerted_list.append(signature)
                            new_memory_string = ", ".join(alerted_list)
                            data_manager.update_user_alert(row_id, new_memory_string)
                            
                        except Exception as msg_error:
                            logger.error(f"Failed to send alert to {u_name}: {str(msg_error)}")
                    else:
                        logger.debug(f"Already alerted {u_name} about {signature}")
    
    except Exception as e:
        logger.error(f"Error processing alerts for user {user_id}: {str(e)}")


def main() -> None:
    """Main execution function"""
    try:
        logger.info("=" * 60)
        logger.info("Flight Deals Bot - Daily Check Started")
        logger.info("=" * 60)
        
        # 1. Setup dates
        today, tomorrow, two_weeks_from_today = setup_dates()
        logger.info(f"Search range: {tomorrow} to {two_weeks_from_today}")
        
        # 2. Get all registered users
        try:
            user_data = data_manager.get_user_data()
            logger.info(f"Retrieved {len(user_data)} registered users")
            print(f"\n📊 Processing {len(user_data)} users...\n")
        except Exception as e:
            logger.critical(f"Failed to retrieve user data: {str(e)}")
            notification_manager.send_admin_notification(
                f"❌ CRITICAL: Failed to retrieve user data\n\nError: {str(e)}"
            )
            return
        
        # 3. Get unique cities
        all_requested_cities = get_unique_cities(user_data)
        logger.info(f"Identified {len(all_requested_cities)} unique cities")
        
        # 4. Search flights for all cities
        if not all_requested_cities:
            logger.warning("No cities to search")
            print("⚠️ No users with cities set")
            return
        
        global_flight_results = search_flights(
            all_requested_cities, 
            tomorrow, 
            two_weeks_from_today
        )
        
        # 5. Distribute results and send alerts
        print("\n📧 Sending alerts...\n")
        alerts_sent = 0
        
        for user in user_data:
            u_id = str(user.get("chatId", ""))
            row_id = user.get("id")
            u_name = user.get("name", "Unknown")
            u_target = int(user.get("targetPrice", 300))
            
            # Validate row_id exists before processing
            if not row_id:
                logger.warning(f"Skipping user {u_name} ({u_id}): missing row_id")
                continue
            
            process_user_alerts(
                user,
                u_id,
                row_id,
                u_name,
                u_target,
                global_flight_results
            )
        
        logger.info("=" * 60)
        logger.info("Flight Deals Bot - Daily Check Completed")
        logger.info("=" * 60)
        print("\n✅ Daily check completed!\n")
    
    except Exception as e:
        logger.critical(f"Critical error in main: {str(e)}")
        try:
            notification_manager.send_admin_notification(
                f"❌ CRITICAL ERROR in Flight Deals Bot\n\nError: {str(e)}"
            )
        except Exception:
            pass


if __name__ == "__main__":
    main()