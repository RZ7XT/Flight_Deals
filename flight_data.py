import logging
from typing import Optional, Dict, Any, List
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class FlightData:
    """Data class for flight information"""
    price: int | str
    origin_airport: str
    destination_airport: str
    out_date: str
    return_date: str


def find_cheapest_flight(data: Optional[Dict[str, Any]], default_return_date: str) -> FlightData:
    """
    Find the cheapest flight from API response
    
    Args:
        data: Raw flight data from SerpAPI
        default_return_date: Default return date if not found
        
    Returns:
        FlightData object with cheapest flight or N/A values
    """
    if data is None or (not data.get("best_flights") and not data.get("other_flights")):
        logger.warning("No flight data available")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    
    all_flights: List[Dict[str, Any]] = data.get("best_flights", []) + data.get("other_flights", [])
    
    if not all_flights:
        logger.warning("Empty flight list")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    
    def get_flight_info(flight_item: Dict[str, Any]) -> tuple[int, str, str, str, str]:
        """Extract flight information from flight item"""
        try:
            price = int(flight_item.get("price", 99999))
            origin = flight_item["flights"][0]["departure_airport"]["id"]
            dest = flight_item["flights"][-1]["arrival_airport"]["id"]
            out_d = flight_item["flights"][0]["departure_airport"]["time"].split(" ")[0]
            
            try:
                ret_d = flight_item["flights"][-1]["arrival_airport"]["time"].split(" ")[0]
            except (KeyError, IndexError):
                ret_d = default_return_date
            
            return price, origin, dest, out_d, ret_d
        except Exception as e:
            logger.error(f"Error parsing flight info: {str(e)}")
            raise
    
    # Initialize with first flight
    try:
        l_price, l_origin, l_dest, l_out, l_ret = get_flight_info(all_flights[0])
        cheapest_flight = FlightData(l_price, l_origin, l_dest, l_out, l_ret)
    except Exception as e:
        logger.error(f"Failed to parse first flight: {str(e)}")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    
    # Find cheapest
    for flight in all_flights[1:]:
        try:
            current_price = int(flight.get("price", 99999))
            # Check if cheapest_flight.price is valid integer before comparing
            if isinstance(cheapest_flight.price, int) and current_price < cheapest_flight.price:
                p, o, d, out_d, ret_d = get_flight_info(flight)
                cheapest_flight = FlightData(p, o, d, out_d, ret_d)
                logger.info(f"Lower price flight found: {d} for {p} JOD")
        except (KeyError, ValueError, TypeError) as e:
            logger.debug(f"Skipped invalid flight entry: {str(e)}")
            continue
    
    return cheapest_flight