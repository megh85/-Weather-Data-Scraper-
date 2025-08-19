# main.py

import requests
from config import API_KEY

def get_weather_data(city):
    """
    Fetches real-time weather data for a specified city from the OpenWeatherMap API.
    """
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # Use "imperial" for Fahrenheit
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: An error occurred while fetching data from the API. {e}")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

def display_weather(data):
    """
    Displays the weather information in a user-friendly format.
    """
    if not data or data.get("cod") != 200:
        print(f"Error: {data.get('message', 'Could not retrieve weather information.')}")
        return

    city_name = data.get("name")
    country = data.get("sys", {}).get("country")
    weather_description = data.get("weather", [{}])[0].get("description", "N/A").capitalize()
    temperature = data.get("main", {}).get("temp")
    feels_like = data.get("main", {}).get("feels_like")
    humidity = data.get("main", {}).get("humidity")
    wind_speed = data.get("wind", {}).get("speed")

    print("\n" + "="*30)
    print(f" Weather in {city_name}, {country}")
    print("="*30)
    print(f"  Description: {weather_description}")
    print(f"  Temperature: {temperature}°C")
    print(f"  Feels Like:  {feels_like}°C")
    print(f"  Humidity:    {humidity}%")
    print(f"  Wind Speed:  {wind_speed} m/s")
    print("="*30 + "\n")

if __name__ == "__main__":
    print("Welcome to the Weather Data Scraper!")
    
    while True:
        city = input("Please enter a city name (or 'quit' to exit): ").strip()
        
        if city.lower() == 'quit':
            print("Exiting the application. Goodbye!")
            break
            
        if not city:
            print("City name cannot be empty. Please try again.")
            continue
            
        weather_data = get_weather_data(city)
        if weather_data:
            display_weather(weather_data)