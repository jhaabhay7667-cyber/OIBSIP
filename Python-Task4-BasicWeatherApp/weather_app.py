
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


print("=" * 45)
print("          BASIC WEATHER APP")
print("=" * 45)


def get_weather(location):

    params = {
        "appid": API_KEY,
        "units": "metric"
    }

    if location.isdigit():
        params["zip"] = location + ",IN"
    else:
        params["q"] = f"{location},IN"

    try:
        print("\nFetching weather information...")

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=(10, 30)
        )

        data = response.json()

        if response.status_code == 404:
            print("Error: City or ZIP code not found.")
            return

        elif response.status_code == 401:
            print("Error: Invalid API key. Please check your API key.")
            return

        elif response.status_code != 200:
            message = data.get("message", "Unknown API error")
            print(f"Error: {message}")
            return

        city = data["name"]
        country = data["sys"]["country"]

        temperature_c = data["main"]["temp"]
        temperature_f = (temperature_c * 9 / 5) + 32

        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"].title()
        wind_speed = data["wind"]["speed"]

        print("\n" + "=" * 45)
        print(f"       WEATHER REPORT: {city}, {country}")
        print("=" * 45)

        print(f"Temperature : {temperature_c:.2f} °C")
        print(f"Temperature : {temperature_f:.2f} °F")
        print(f"Humidity    : {humidity}%")
        print(f"Condition   : {condition}")
        print(f"Wind Speed  : {wind_speed} m/s")

        print("=" * 45)

    except requests.exceptions.Timeout:
        print("Error: Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection. Please check your network.")

    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")

    except (json.JSONDecodeError, ValueError):
        print("Error: Unable to read weather data from the server.")

    except (KeyError, IndexError, TypeError):
        print("Error: Weather information is incomplete or unavailable.")


# Check API key before starting
if not API_KEY:
    print("\nError: API key not found.")
    print("Please configure OPENWEATHER_API_KEY in your .env file.")

else:
    while True:

        location = input(
            "\nEnter city name or Indian PIN code: "
        ).strip()

        if location == "":
            print("Error: Location cannot be empty.")
            continue

        get_weather(location)

        choice = input(
            "\nDo you want to check another location? (y/n): "
        ).strip().lower()

        if choice != "y":
            print("\nThank you for using Basic Weather App!")
            print("Have a nice day!")
            break
