# Weather Notifier

A simple Python script that fetches the current temperature in Chicago using the Meteosource API.

## Features

- Fetches current temperature for Chicago
- Temperature displayed in Fahrenheit
- Simple command-line output
- Error handling for API failures
- Secure API key management

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Get an API key:**
   - Sign up for a free account at [Meteosource](https://www.meteosource.com/client/sign-up)
   - Get your API key from the dashboard

3. **Set your API key:**
   ```bash
   # Copy the example file and add your key
   cp .env.example .env
   # Edit .env file and replace with your actual API key
   ```

## Usage

Run the script to get the current Chicago temperature:

```bash
python main.py
```

**Example output:**
```
🌡️ Current temperature in Chicago: 78.5°F
```

## Requirements

- Python 3.6+
- `requests` library
- `python-dotenv` library
- Valid Meteosource API key
