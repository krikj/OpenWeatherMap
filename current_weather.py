import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather?"
print("Welcome to the Weather App!")


def current_weather(city_name: str, language: str = "en"):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric",
        "lang": language,
    }
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  # Raises HTTPError
        weather_data = response.json()
        temp = weather_data['main']['temp']
        description = weather_data['weather'][0]['description']
        sunrise = datetime.fromtimestamp(weather_data['sys']['sunrise']).strftime('%H:%M')
        sunset = datetime.fromtimestamp(weather_data['sys']['sunset']).strftime('%H:%M')
        print("=" * 30)
        print(f"Current weather in {city_name}:")
        print(f"Temperature: {temp}°C")
        print(f"Description: {description.capitalize()}")
        print(f"Sunrise: {sunrise}")
        print(f"Sunset: {sunset}")
        print("=" * 30)
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")


if __name__ == "__main__":

    cities = ["Berlin", "Aachen", "Stuttgart"]
    languages = ["en", "de"]
    for city in cities:
        for lang in languages:
            current_weather(city, lang)

    while True:
        city = input("Enter the city name or exit: ").strip().lower().capitalize()
        if city == "Exit":
            break
        current_weather(city)
