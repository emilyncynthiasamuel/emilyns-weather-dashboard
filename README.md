# Emilyn's Weather Dashboard

## 1. Project Description

Weather Dashboard is a Python-based desktop application which gets and displays weather information using Open-Meteo API. It allows the user to view current weather details, check a five-day weather forecast, save favourite locations and view temperature charts.

## 2. Installation and Execution Guide

**Step 1: Download the project**

Download or clone this repository to your computer.

**Step 2: Create a virtual environment**

Open the project folder in VS Code and run:

```bash
python -m venv .venv
```

**Step 3: Install the required libraries**

```bash
pip install -r requirements.txt
```

**Step 4: Run the application**

```bash
python main.py
```
The Weather Dashboard window will open. Please enter the latitude and longitude to get weather information.

## 3. Features

- Displays current temperature, humidity and wind speed.
- Provides a 5 Day weather forecast.
- Allows Users to save and load favourite locations.
- Displays maximum and minimum temperatures in a chart.
- Includes input validation and error handling.

## 4. Technologies Used

- Python 3.13
- Tkinter
- Requests
- JSON
- Matplotlib
- Open-Meteo API

## 5. Project Files

- `main.py` – Main Application.
- `requirements.txt` – Lists the external Python libraries which are required.
- `favourites.json` – Created automatically when favourite locations are saved.

## 6. API 

This project uses the Open-Meteo Forecast API (Publicly Accessible API) to get the current weather information and 5 Day forecasts. An API key is not required for running this application.
