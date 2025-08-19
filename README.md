# Real-Time Weather Data Scraper

A simple Python command-line application to fetch and display real-time weather data for any city using the OpenWeatherMap API.

## Features

- Fetches current weather information.
- Displays temperature, weather description, humidity, and wind speed.
- User-friendly command-line interface.
- Securely manages the API key using a `.env` file.

## Prerequisites

- Python 3.x
- An API key from [OpenWeatherMap](https://openweathermap.org/api)

## Setup and Installation

1.  **Clone the repository or download the files.**

2.  **Create a virtual environment (recommended):**
    ```sh
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required packages:**
    ```sh
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** in the root directory of the project (`weather_app/`) and add your OpenWeatherMap API key:
    ```
    API_KEY="YOUR_SECRET_API_KEY"
    ```
    Replace `"YOUR_SECRET_API_KEY"` with the actual key you obtained from the OpenWeatherMap website.

## How to Run the Application

1.  Make sure you are in the root directory of the project (`weather_app/`).

2.  Run the `main.py` script from your terminal:
    ```sh
    python main.py
    ```

3.  You will be prompted to enter a city name. Type the name of the city and press Enter.

4.  The current weather data for the specified city will be displayed.

5.  To check another city, simply enter a new name. To exit the application, type `quit` and press Enter.

## Example Usage
 TO RUN TYPE python main.py
 TO RUN #2 main_gui.py
PS D:\weather project> main_gui.py
python main_gui.py #final run