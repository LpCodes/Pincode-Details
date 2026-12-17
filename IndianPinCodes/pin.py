import requests
from typing import Dict, List, Any, Optional

def getpin(pincode: int | str) -> Optional[List[Dict[str, Any]]]:
    """
    Fetches details for a given Indian postal pincode.

    Args:
        pincode (int | str): The 6-digit pincode to fetch details for.

    Returns:
        Optional[List[Dict[str, Any]]]: A list of post offices matching the pincode, 
        or None if an error occurs or no data is found.
    """
    # Clean and validate input
    pin_str = str(pincode).strip()
    if not pin_str.isdigit() or len(pin_str) != 6:
        print("Error: Please enter a valid 6-digit pincode.")
        return None

    url = f"https://api.postalpincode.in/pincode/{pin_str}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Raises exception for HTTP errors (404, 500, etc.)
        
        result = response.json()
        if not result or not isinstance(result, list):
            print("Error: Unexpected response format from postal API.")
            return None
            
        data = result[0]
        
        if data.get("Status") == "Success":
            post_offices = data.get("PostOffice", [])
            if post_offices:
                # Optionally print a summary for console users, but RETURN the data
                print(f"Successfully fetched details for Pincode: {pin_str}\n")
                for d in post_offices:
                    print(
                        f"Name --> {d.get('Name')}\n"
                        f"Region --> {d.get('Region')}\n"
                        f"District --> {d.get('District')}\n"
                        f"Division --> {d.get('Division')}\n"
                        f"Block --> {d.get('Block')}\n"
                        f"Circle --> {d.get('Circle')}\n"
                        f"State --> {d.get('State')}\n"
                        f"-" * 30
                    )
                return post_offices
            else:
                print(f"Sorry, no post office data was found for the pincode {pin_str}.")
                return None
        else:
            message = data.get('Message', 'Unknown error')
            print(f"API Error: {message}")
            return None
            
    except requests.exceptions.Timeout:
        print("Error: The request timed out. Please check your internet connection.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"An error occurred while making the API request: {e}")
        return None