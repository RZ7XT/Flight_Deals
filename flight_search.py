import logging
from datetime import date
from typing import Optional, Dict, Any
from requests_cache import CachedSession
import config
from utils import retry_on_failure

logger = logging.getLogger(__name__)


class FlightSearch:
    """Handle flight search queries via SerpAPI"""
    
    def __init__(self) -> None:
        """Initialize flight search with API key"""
        self.SERPAPI = config.SERPAPI_API_KEY
        if not self.SERPAPI:
            logger.warning("SERPAPI_API_KEY not set in environment")
        self.session = CachedSession(expire_after=config.CACHE_EXPIRE_HOURS * 3600)
    
    @retry_on_failure(max_retries=config.MAX_RETRIES)
    def check_flights(
        self, 
        origin_city_code: str, 
        destination_city_code: str, 
        from_time: date, 
        to_time: date
    ) -> Optional[Dict[str, Any]]:
        """
        Search for flights between two cities
        
        Args:
            origin_city_code: IATA code of origin city
            destination_city_code: IATA code of destination city
            from_time: Departure date
            to_time: Return date
            
        Returns:
            Flight data dictionary or None on error
        """
        params = {
            "engine": "google_flights",
            "departure_id": origin_city_code,
            "arrival_id": destination_city_code,
            "outbound_date": from_time,
            "return_date": to_time,
            "type": "1",
            "adults": "1",
            "currency": config.DEFAULT_CURRENCY,
            "deep_search": "true",
            "api_key": self.SERPAPI
        }
        
        try:
            logger.info(f"Searching flights: {origin_city_code} -> {destination_city_code}")
            flights = self.session.get(
                "https://serpapi.com/search?engine=google_flights", 
                params=params,
                timeout=10
            )
            
            if flights.status_code != 200:
                logger.error(
                    f"Flight search failed (HTTP {flights.status_code}): "
                    f"{flights.text[:200]}"
                )
                return None
            
            data = flights.json()
            
            if "error" in data:
                logger.error(f"SerpAPI error: {data['error']}")
                return None
            
            logger.info(f"Successfully retrieved flight data for {destination_city_code}")
            return data
            
        except Exception as e:
            logger.error(f"Exception during flight search: {str(e)}")
            raise
