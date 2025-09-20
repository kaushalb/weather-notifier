# Weather Notifier API

A simple Python Flask API that provides current weather information for Chicago using the Meteosource API.

## Features

- REST API endpoint to get current weather in Chicago
- Temperature in Fahrenheit (US units)
- Comprehensive weather data including humidity, pressure, wind speed, UV index, visibility
- Error handling for API failures
- Clean JSON responses

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get an API key:**
   - Sign up for a free account at [Meteosource](https://www.meteosource.com/client/sign-up)
   - Get your API key from the dashboard

3. **Set your API key (choose one method):**

   **Option A: Environment Variable (Recommended for production)**
   ```bash
   export METEOSOURCE_API_KEY="your_actual_api_key_here"
   ```

   **Option B: .env File (Recommended for development)**
   ```bash
   # Copy the example file and add your key
   cp .env.example .env
   # Edit .env file and replace with your actual API key
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

## API Endpoints

### GET /weather
Returns current weather data for Chicago.

**Response example:**
```json
{
  "status": "success",
  "data": {
    "city": "Chicago",
    "country": "US",
    "temperature": 72.5,
    "feels_like": 75.2,
    "humidity": 65,
    "pressure": 30.12,
    "description": "partly cloudy",
    "weather_icon": "partly_cloudy",
    "wind_speed": 8.5,
    "wind_direction": 180,
    "visibility": 10.0,
    "uv_index": 3,
    "timestamp": "2025-09-20 12:08:18"
  }
}
```

### GET /
Returns API information and available endpoints.

## Usage

Once running, you can test the API:

```bash
# Get weather data
curl http://localhost:5001/weather

# Get API info
curl http://localhost:5001/
```

The server runs on `http://localhost:5001` by default.
