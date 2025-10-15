from flask import Flask, render_template, request, jsonify
import requests
import os
import sys
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

app = Flask(__name__)

# --- CONFIGURATION ---
# Get API Key and check if it loaded successfully (CRITICAL FIX)
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    # If the key is missing, print a clear error and exit immediately
    print("FATAL ERROR: API_KEY not found. Ensure you have a .env file with API_KEY=YOUR_KEY")
    sys.exit(1)

# Set default port
PORT = int(os.getenv("PORT", 5000))

# --- ROUTES ---

@app.route("/")
def home():
    # Renders the index.html page from the 'templates' folder
    return render_template("index.html")

@app.route("/weather")
def get_weather():
    """Fetches weather data from OpenWeatherMap for a given city."""
    
    city = request.args.get("city")
    
    # Input Validation
    if not city:
        return jsonify({"error": "City name is required."}), 400

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": city, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        # API Response Validation
        if response.status_code != 200:
            error_message = data.get("message", "Unknown error contacting weather API.")
            return jsonify({"error": error_message.capitalize()}), response.status_code

        # Successful Data Extraction
        weather = {
            "city": data["name"],
            "temp": round(data["main"]["temp"], 1), # Rounded temperature
            "description": data["weather"][0]["description"].capitalize(), 
            "icon": data["weather"][0]["icon"]
        }
        return jsonify(weather)

    except requests.exceptions.RequestException as e:
        # Handle network-related errors (e.g., connection timeout)
        return jsonify({"error": f"Network Error: Could not connect to the weather service."}), 503
    
    except Exception as e:
        # Catch any other unexpected errors
        return jsonify({"error": f"An unexpected error occurred: {str(e)}"}), 500

# --- RUN APP ---
if __name__ == "__main__":
    app.run(debug=True, port=PORT)