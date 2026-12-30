import tkinter as tk
from tkinter import messagebox
import requests


# Open-Meteo weather condition descriptions
WEATHER_CODES = {
    0: "Clear Sky",
    1: "Mainly Clear",
    2: "Partly Cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing Rime Fog",
    51: "Light Drizzle",
    53: "Moderate Drizzle",
    55: "Dense Drizzle",
    56: "Freezing Drizzle",
    57: "Dense Freezing Drizzle",
    61: "Slight Rain",
    63: "Moderate Rain",
    65: "Heavy Rain",
    66: "Freezing Rain",
    67: "Heavy Freezing Rain",
    71: "Slight Snowfall",
    73: "Moderate Snowfall",
    75: "Heavy Snowfall",
    77: "Snow Grains",
    80: "Slight Rain Showers",
    81: "Moderate Rain Showers",
    82: "Violent Rain Showers",
    85: "Slight Snow Showers",
    86: "Heavy Snow Showers",
    95: "Thunderstorm",
    96: "Thunderstorm with Hail",
    99: "Heavy Thunderstorm with Hail"
}


class WeatherApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Weather App")
        self.root.geometry("650x650")
        self.root.resizable(True, True)
        self.root.configure(bg="#eaf4fc")

        # Heading
        title = tk.Label(
            root,
            text="WEATHER APP",
            font=("Arial", 26, "bold"),
            bg="#eaf4fc",
            fg="#164e80"
        )
        title.pack(pady=25)

        subtitle = tk.Label(
            root,
            text="Check real-time weather information",
            font=("Arial", 12),
            bg="#eaf4fc",
            fg="#555555"
        )
        subtitle.pack(pady=5)

        # City input
        input_frame = tk.Frame(root, bg="#eaf4fc")
        input_frame.pack(pady=25)

        tk.Label(
            input_frame,
            text="Enter City Name:",
            font=("Arial", 12, "bold"),
            bg="#eaf4fc"
        ).pack(side="left", padx=8)

        self.city_entry = tk.Entry(
            input_frame,
            font=("Arial", 13),
            width=22,
            relief="solid",
            bd=1
        )
        self.city_entry.pack(side="left", padx=5)
        self.city_entry.bind("<Return>", lambda event: self.get_weather())

        # Search button
        self.search_button = tk.Button(
            root,
            text="GET WEATHER",
            font=("Arial", 12, "bold"),
            bg="#1976d2",
            fg="white",
            activebackground="#125ca1",
            activeforeground="white",
            width=18,
            relief="flat",
            cursor="hand2",
            command=self.get_weather
        )
        self.search_button.pack(pady=10)

        # Weather information card
        self.weather_frame = tk.Frame(
            root,
            bg="white",
            bd=1,
            relief="solid",
            padx=25,
            pady=20
        )
        self.weather_frame.pack(padx=35, pady=25, fill="both", expand=True)

        self.city_label = tk.Label(
            self.weather_frame,
            text="Search for a city",
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#164e80"
        )
        self.city_label.pack(pady=8)

        self.condition_label = tk.Label(
            self.weather_frame,
            text="Weather information will appear here",
            font=("Arial", 12),
            bg="white",
            fg="#555555"
        )
        self.condition_label.pack(pady=8)

        self.temperature_label = tk.Label(
            self.weather_frame,
            text="-- °C",
            font=("Arial", 34, "bold"),
            bg="white",
            fg="#1976d2"
        )
        self.temperature_label.pack(pady=10)

        self.details_label = tk.Label(
            self.weather_frame,
            text="Humidity: --\nFeels Like: --\nWind Speed: --",
            font=("Arial", 13),
            bg="white",
            fg="#333333",
            justify="left"
        )
        self.details_label.pack(pady=15)

        self.status_label = tk.Label(
            root,
            text="Powered by Open-Meteo",
            font=("Arial", 9),
            bg="#eaf4fc",
            fg="#666666"
        )
        self.status_label.pack(pady=8)

    def get_weather(self):

        city = self.city_entry.get().strip()

        if not city:
            messagebox.showwarning(
                "Input Required",
                "Please enter a city name."
            )
            return

        self.search_button.config(
            state="disabled",
            text="PLEASE WAIT..."
        )
        self.status_label.config(text="Fetching weather information...")
        self.root.update_idletasks()

        try:
            # Step 1: Find city coordinates
            geo_url = "https://geocoding-api.open-meteo.com/v1/search"

            geo_params = {
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            }

            geo_response = requests.get(
                geo_url,
                params=geo_params,
                timeout=10
            )
            geo_response.raise_for_status()

            geo_data = geo_response.json()
            results = geo_data.get("results", [])

            if not results:
                raise ValueError(
                    "City not found. Please check the city name."
                )

            location = results[0]

            latitude = location["latitude"]
            longitude = location["longitude"]

            city_name = location["name"]
            country = location.get("country", "")
            region = location.get("admin1", "")

            # Step 2: Get current weather
            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "timezone": "auto"
            }

            weather_response = requests.get(
                weather_url,
                params=weather_params,
                timeout=10
            )
            weather_response.raise_for_status()

            weather_data = weather_response.json()
            current = weather_data["current"]

            # Step 3: Extract weather details
            temperature = current["temperature_2m"]
            humidity = current["relative_humidity_2m"]
            feels_like = current["apparent_temperature"]
            wind_speed = current["wind_speed_10m"]
            weather_code = current["weather_code"]

            temperature_f = (temperature * 9 / 5) + 32
            feels_like_f = (feels_like * 9 / 5) + 32

            condition = WEATHER_CODES.get(
                weather_code,
                "Unknown Weather Condition"
            )

            # Step 4: Display results
            full_location = city_name

            if region:
                full_location += f", {region}"

            if country:
                full_location += f", {country}"

            self.city_label.config(text=full_location)

            self.condition_label.config(text=condition)

            self.temperature_label.config(
                text=f"{temperature:.1f} °C  |  {temperature_f:.1f} °F"
            )

            self.details_label.config(
                text=(
                    f"Humidity: {humidity}%\n\n"
                    f"Feels Like: {feels_like:.1f} °C "
                    f"({feels_like_f:.1f} °F)\n\n"
                    f"Wind Speed: {wind_speed} km/h"
                )
            )

            self.status_label.config(
                text="Weather updated successfully!"
            )

        except ValueError as error:
            messagebox.showerror("Weather Error", str(error))
            self.status_label.config(text="Unable to find the city.")

        except requests.exceptions.RequestException:
            messagebox.showerror(
                "Connection Error",
                "Unable to connect to the weather service.\n"
                "Please check your internet connection and try again."
            )
            self.status_label.config(text="Connection failed.")

        except (KeyError, TypeError):
            messagebox.showerror(
                "Data Error",
                "Unable to read weather information. Please try again."
            )
            self.status_label.config(text="Weather data unavailable.")

        finally:
            self.search_button.config(
                state="normal",
                text="GET WEATHER"
            )


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()