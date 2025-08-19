import customtkinter as ctk
import requests
from PIL import Image
import io

API_KEY = "b3f2809b7a145795fc63b6963ca75d8b"  # Your OpenWeatherMap API key from the logs
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
ICON_URL = "https://openweathermap.org/img/wn/{}@2x.png"

def get_weather(city_name):
    """Fetches weather data for a given city."""
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

class WeatherApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Weather App")
        self.geometry("400x450")

        # Set appearance and color theme
        ctk.set_appearance_mode("System")  # Options: "System", "Dark", "Light"
        ctk.set_default_color_theme("blue")  # Options: "blue", "dark-blue", "green"

        # --- Create Widgets ---
        self.city_entry = ctk.CTkEntry(self, placeholder_text="Enter a city name")
        self.city_entry.pack(pady=10, padx=20, fill="x")

        self.search_button = ctk.CTkButton(self, text="Search", command=self.display_weather)
        self.search_button.pack(pady=10)

        self.weather_frame = ctk.CTkFrame(self)
        self.weather_frame.pack(pady=20, padx=20, fill="both", expand=True)

        self.city_label = ctk.CTkLabel(self.weather_frame, text="", font=("Helvetica", 24, "bold"))
        self.city_label.pack(pady=10)
        
        self.weather_icon_label = ctk.CTkLabel(self.weather_frame, text="")
        self.weather_icon_label.pack()

        self.temperature_label = ctk.CTkLabel(self.weather_frame, text="", font=("Helvetica", 36, "bold"))
        self.temperature_label.pack(pady=5)

        self.description_label = ctk.CTkLabel(self.weather_frame, text="", font=("Helvetica", 18))
        self.description_label.pack(pady=5)

        self.details_label = ctk.CTkLabel(self.weather_frame, text="", font=("Helvetica", 14))
        self.details_label.pack(pady=10)

    def display_weather(self):
        city = self.city_entry.get()
        if not city:
            self.description_label.configure(text="Please enter a city.")
            return

        weather_data = get_weather(city)

        if weather_data and weather_data.get("cod") == 200:
            self.city_label.configure(text=weather_data['name'])
            
            # Update temperature and description
            temp = f"{weather_data['main']['temp']:.1f}°C"
            self.temperature_label.configure(text=temp)
            
            description = weather_data['weather'][0]['description'].title()
            self.description_label.configure(text=description)

            # Update details
            feels_like = f"{weather_data['main']['feels_like']:.1f}°C"
            humidity = f"{weather_data['main']['humidity']}%"
            wind_speed = f"{weather_data['wind']['speed']} m/s"
            details = f"Feels Like: {feels_like}  |  Humidity: {humidity}  |  Wind: {wind_speed}"
            self.details_label.configure(text=details)

            # Update weather icon
            icon_code = weather_data['weather'][0]['icon']
            icon_response = requests.get(ICON_URL.format(icon_code))
            if icon_response.status_code == 200:
                icon_data = Image.open(io.BytesIO(icon_response.content))
                weather_icon = ctk.CTkImage(light_image=icon_data, size=(100, 100))
                self.weather_icon_label.configure(image=weather_icon)
        else:
            self.city_label.configure(text="City Not Found")
            self.temperature_label.configure(text="")
            self.description_label.configure(text="")
            self.details_label.configure(text="")
            self.weather_icon_label.configure(image=None)


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()