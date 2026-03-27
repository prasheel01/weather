import requests

# --- Configuration ---
API_KEY = ""
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def fetch_weather_data(city_name, units="metric"):
    """
    Business logic to fetch and filter weather data.
    Returns a dictionary of results or None if an error occurs.
    """
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': units
    }

    try:
        response = requests.get(BASE_URL, params=params)
        # Raise an exception for 4xx or 5xx status codes
        response.raise_for_status() 
        data = response.json()

        # Extract only the necessary fields for the GUI
        processed_data = {
            "city": data.get("name"),
            "temp": data["main"].get("temp"),
            "humidity": data["main"].get("humidity"),
            "description": data["weather"][0].get("description").capitalize(),
            "icon": data["weather"][0].get("icon"),
            "status_code": 200
        }
        return processed_data

    except requests.exceptions.HTTPError:
        # Returns a specific error code if the city isn't found
        return {"status_code": 404, "message": "City not found"}
    except requests.exceptions.RequestException:
        # Handles connection/timeout issues
        return {"status_code": 500, "message": "Connection error"}

def get_icon_url(icon_code):
    """Helper to generate the URL for weather icons."""
    return f"http://openweathermap.org/img/wn/{icon_code}@2x.png"