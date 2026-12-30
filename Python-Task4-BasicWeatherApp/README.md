# Task 4 – Basic Weather App 🌦️

## Project Overview
A Python desktop application that allows users to search for a city and view its current weather information using the free Open-Meteo API.

## Features
- Search weather by city name.
- Display current temperature in Celsius and Fahrenheit.
- Display feels-like temperature.
- Show humidity percentage.
- Display wind speed in km/h.
- Show weather conditions.
- Handle invalid city names.
- Handle internet connection and API errors.
- User-friendly Tkinter graphical interface.

## Technologies Used
- Python
- Tkinter
- Requests
- Open-Meteo Geocoding API
- Open-Meteo Weather API

## Project Structure

```text
Python-Task4-BasicWeatherApp/
├── main.py
├── README.md
├── requirements.txt
└── screenshots/
    └── 01_weather_app.png
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gurramsuryarushimita4052-star/OIBSIP.git
```

### 2. Navigate to the Project

```bash
cd OIBSIP/Python-Task4-BasicWeatherApp
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python main.py
```

## API Information

This project uses the free Open-Meteo API.

- Geocoding API: Finds the latitude and longitude of a city.
- Weather API: Retrieves current weather information.

No API key is required.

Website: https://open-meteo.com/

## Learning Outcomes

- Working with REST APIs.
- Sending HTTP requests using Python Requests.
- Processing JSON responses.
- Building desktop applications using Tkinter.
- Handling exceptions and API errors.
- Converting Celsius to Fahrenheit.
- Developing a Python application with a graphical interface.

## Internship Information

**Internship:** Oasis Infobyte AICTE SIP – January 2027

**Domain:** Python Programming

**Task:** Task 4 – Basic Weather App

**Developed by:** Gurram Surya Rushimita

**GitHub:** https://github.com/gurramsuryarushimita4052-star