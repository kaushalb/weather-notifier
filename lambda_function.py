import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Meteosource API configuration
API_KEY = os.getenv('METEOSOURCE_API_KEY')
if not API_KEY:
    raise ValueError("METEOSOURCE_API_KEY environment variable is required")

BASE_URL = "https://www.meteosource.com/api/v1/free/point"
PLACE_ID = "chicago"

def get_chicago_weather():
    """
    Fetch current weather data for Chicago from Meteosource API
    """
    try:
        # Construct the API parameters
        params = {
            'place_id': PLACE_ID,
            'sections': 'current',
            'timezone': 'UTC',
            'language': 'en',
            'units': 'us',
            'key': API_KEY
        }
        
        # Make the API request
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        
        # Parse the JSON response
        weather_data = response.json()

        print(weather_data)

        current = weather_data['current']
        
        temperature = current.get('temperature')
        return temperature
        
    except requests.exceptions.RequestException as e:
        print(f"❌ API request failed: {e}")
        return None
    except KeyError as e:
        print(f"❌ Unexpected API response format: {e}")
        return None
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")
        return None

def lambda_handler(event, context):
    """
    AWS Lambda handler that fetches Chicago weather and returns the current
    temperature in an API Gateway-compatible response.
    """
    temp = get_chicago_weather()
    if temp is not None:
        body = f"🌡️ Current temperature in Chicago: {temp}°F"
        return {
            "statusCode": 200,
            "body": body
        }
    else:
        return {
            "statusCode": 500,
            "body": "❌ Failed to get weather data"
        }

if __name__ == '__main__':
    temp = get_chicago_weather()
    if temp is not None:
        print(f"🌡️ Current temperature in Chicago: {temp}°F")
    else:
        print("❌ Failed to get weather data")
