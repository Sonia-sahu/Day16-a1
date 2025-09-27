import os
import requests
from flask import Flask, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

def get_weather_from_api(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    if response.status_code != 200 or "main" not in data:
        return None
    return data["main"]["temp"]

@app.route('/weather/<city>')
def weather(city):
    temperature = get_weather_from_api(city)
    if temperature is None:
        return jsonify({"error": "City not found"}), 404
    return jsonify({"city": city, "temperature": temperature})

if __name__ == "__main__":
    app.run(debug=True)
