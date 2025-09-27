from django.http import JsonResponse
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def get_weather_from_api(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"
    response = requests.get(url)
    data = response.json()
    if response.status_code != 200 or "main" not in data:
        return None
    return data["main"]["temp"]

def weather_view(request, city):
    temperature = get_weather_from_api(city)
    if temperature is None:
        return JsonResponse({"error": "City not found"}, status=404)
    return JsonResponse({"city": city, "temperature": temperature})
