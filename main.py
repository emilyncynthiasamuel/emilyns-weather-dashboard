# We are importing the required modules for the GUI, weather API, JSON files and temperature chart.
import tkinter as tk
import requests
import json
import matplotlib.pyplot as plt
# Now, we are creating the class that contains the Weather Dashboard.
class EmilynsWeatherDashboard:
    # Here, we are setting up the main window and all the Dashboard Components.
    def __init__(self, root):
        self.root = root
        # We are setting up the Title of the Application and the Window Size.
        self.root.title("Emilyn's Weather Dashboard")
        self.root.geometry("700x750")
        # We are creating the Main Heading here.
        self.heading = tk.Label(
            self.root,
            text="Weather Dashboard",
            font=("Arial", 20))
        self.heading.pack(pady=20)
        # Here, we are creating a Label for the Location Name.
        self.location_name_label = tk.Label(
            self.root,
            text="Enter Location Name:")
        self.location_name_label.pack()
        # We are creating an Entry box to enter the Location Name.
        self.enter_location = tk.Entry(self.root)
        self.enter_location.pack(pady=5)
        # Now, we are creating a Label for entering the Latitude.
        self.latitude_label = tk.Label(
            self.root,
            text="Please Enter The Latitude:")
        self.latitude_label.pack()
        # We are creating an Entry box to enter the Latitude Value.
        self.enter_latitude = tk.Entry(self.root)
        self.enter_latitude.pack(pady=5)
        # Here, we are creating a Label for entering the Longitude.
        self.longitude_label = tk.Label(
            self.root,
            text="Please Enter The Longitude:")
        self.longitude_label.pack()
        # We are creating an Entry box to enter the Longitude Value.
        self.enter_longitude = tk.Entry(self.root)
        self.enter_longitude.pack(pady=5)
        # Now, we are creating a Button to Get the Weather Information.
        self.find_weather_button = tk.Button(
            self.root,
            text="Get Weather",
            command=self.get_weather)
        self.find_weather_button.pack(pady=15)
        # We are creating a Label to display the Current Weather Information.
        self.weather_label = tk.Label(
            self.root,
            text="Weather Information Will Appear Here")
        self.weather_label.pack(pady=5)
        # Here, we are creating another Label for the 5-Day Weather Forecast.
        self.weather_forecast_label = tk.Label(
            self.root,
            text="5-Day Weather Forecast")
        self.weather_forecast_label.pack(pady=5)
        # We are creating a Button to Save a Favourite Location.
        self.save_favourite_button = tk.Button(
            self.root,
            text="Save Favourite",
            command=self.save_favourite)
        self.save_favourite_button.pack(pady=5)
        # Now, we are creating a Button to Load a Saved Favourite Location.
        self.load_favourite_button = tk.Button(
            self.root,
            text="Load Favourite",
            command=self.load_favourite)
        self.load_favourite_button.pack(pady=5)
        # Finally, we are creating a Label to display Favourite Location Messages.
        self.favourite_label = tk.Label(self.root, text="")
        self.favourite_label.pack(pady=5)
    # Here, we are creating a method to Get Weather Data from the Open-Meteo API.
    def get_weather(self):
        # First, we are getting the Latitude and Longitude entered by the user.
        latitude = self.enter_latitude.get()
        longitude = self.enter_longitude.get()
        # Before making the API Request, we are checking whether both coordinates are entered.
        if latitude == "" or longitude == "":
            self.weather_label.config(
                text="Please enter both coordinates.")
            return
        # Now, we are converting the entered coordinates into Decimal Numbers.
        try:
            latitude = float(latitude)
            longitude = float(longitude)
        # If the entered values are not Numbers, we are displaying an Error Message.
        except ValueError:
            self.weather_label.config(
                text="Please enter valid numbers.")
            return
        # Here, we are checking whether the Latitude is within its Valid Range.
        if latitude < -90 or latitude > 90:
            self.weather_label.config(text="Invalid Latitude.")
            return
        # Similarly, we are checking whether the Longitude is within its Valid Range.
        if longitude < -180 or longitude > 180:
            self.weather_label.config(text="Invalid Longitude.")
            return
        # Now, we are storing the Address of the Open-Meteo Weather API.
        url = "https://api.open-meteo.com/v1/forecast"
        # We are preparing a Dictionary with the Coordinates and Weather Details required from the API.
        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,relative_humidity_2m,"
                "wind_speed_10m"
            ),
            "daily": (
                "temperature_2m_max,temperature_2m_min"
            ),
            "forecast_days": 5,
            "timezone": "auto"}
        # Here, we are using try to handle possible Errors during the API Request.
        try:
            # We are sending a GET Request to the API with the required Parameters.
            response = requests.get(
                url,
                params=params,
                timeout=5)
            # Now, we are checking whether the API Request was successful.
            response.raise_for_status()
            # We are converting the API Response into Python Data using json().
            data = response.json()
            # Here, we are extracting the Current Weather Information from the API Response.
            weather = data["current"]
            # We are getting the Temperature, Humidity, Wind Speed and Time values.
            temperature = weather["temperature_2m"]
            humidity = weather["relative_humidity_2m"]
            wind_speed = weather["wind_speed_10m"]
            weather_time = weather["time"]
            # Now, we are displaying the Current Weather Details in the Dashboard.
            self.weather_label.config(
                text=f"Temperature: {temperature} °C\n"
                     f"Humidity: {humidity} %\n"
                     f"Wind Speed: {wind_speed} km/h\n"
                     f"Time: {weather_time}")
            # Next, we are extracting the Daily Forecast and preparing its Display Text.
            forecast = data["daily"]
            forecast_text = "5-Day Weather Forecast\n"
            # Here, we are using a for Loop to add the Date and Temperatures for all Five Days.
            for i in range(5):
                forecast_text += (
                    f"{forecast['time'][i]}: "
                    f"Maximum "
                    f"{forecast['temperature_2m_max'][i]} °C | "
                    f"Minimum "
                    f"{forecast['temperature_2m_min'][i]} °C\n")
            # Once the Forecast is ready, we are displaying it in the Dashboard.
            self.weather_forecast_label.config(text=forecast_text)
            # Now, we are plotting the Maximum Temperatures for the Five Forecast Days.
            plt.plot(
                forecast["time"],
                forecast["temperature_2m_max"],
                marker="o",
                label="Maximum Temperature")
            # Similarly, we are plotting the Minimum Temperatures for the same Five Days.
            plt.plot(
                forecast["time"],
                forecast["temperature_2m_min"],
                marker="o",
                label="Minimum Temperature")
            # Here, we are adding a Title, Axis Labels and a Legend to the Temperature Chart.
            plt.title("5-Day Temperature Forecast")
            plt.xlabel("Date")
            plt.ylabel("Temperature (°C)")
            plt.legend()
            # Finally, we are displaying the Temperature Chart.
            plt.show()
        # Here, if the API Request fails, we are displaying an Error Message instead of stopping the Application.
        except requests.exceptions.RequestException as error:
            self.weather_label.config(
                text="Unable to retrieve weather data.")
            print("Error:", error)
    # Now, we are creating a method to Save Favourite Locations in a JSON File.
    def save_favourite(self):
        # First, we are getting the Location Name, Latitude and Longitude from the Entry Boxes.
        location = self.enter_location.get().strip()
        latitude = self.enter_latitude.get()
        longitude = self.enter_longitude.get()
        # Before saving, we are checking whether the Location Name has been entered.
        if location == "":
            self.favourite_label.config(
                text="Please enter a location name.")
            return
        # Here, we are opening the JSON File to read Previously Saved Locations.
        try:
            with open("favourites.json", "r") as file:
                saved_locations = json.load(file)
        # If the JSON File does not exist, we are starting with an Empty Dictionary.
        except FileNotFoundError:
            saved_locations = {}
        # Now, we are adding the New Location and its Coordinates to the Dictionary.
        saved_locations[location] = {
            "latitude": latitude,
            "longitude": longitude}
        # Next, we are opening the JSON File in Write Mode to Save the Updated Locations.
        try:
            with open("favourites.json", "w") as file:
                json.dump(saved_locations, file)
            # If the Location is saved successfully, we are displaying a Confirmation Message.
            self.favourite_label.config(
                text="Favourite Location Saved!")
        # Here, if there is a problem writing to the File, we are displaying an Error Message.
        except OSError:
            self.favourite_label.config(
                text="Unable to Save Location.")
    # Here, we are creating a method to Load Previously Saved Favourite Locations.
    def load_favourite(self):
        # First, we are getting the Location Name entered by the user.
        location = self.enter_location.get().strip()
        # Now, we are opening the JSON File to read the Saved Locations.
        try:
            with open("favourites.json", "r") as file:
                favourites = json.load(file)
            # We are checking whether the Entered Location exists in the Dictionary.
            if location in favourites:
                # If the Location is found, we are replacing the Latitude with its Saved Value.
                self.enter_latitude.delete(0, tk.END)
                self.enter_latitude.insert(
                    0, favourites[location]["latitude"])
                # Similarly, we are replacing the Longitude with its Saved Value.
                self.enter_longitude.delete(0, tk.END)
                self.enter_longitude.insert(
                    0, favourites[location]["longitude"])
                # Once the Location is loaded, we are displaying a Confirmation Message.
                self.favourite_label.config(
                    text="Favourite Location Loaded!")
            # If the Location is not found, we are informing the user.
            else:
                self.favourite_label.config(
                    text="Location Not Found.")
        # If the JSON File does not exist, we are informing the user that no Favourites are saved.
        except FileNotFoundError:
            self.favourite_label.config(
                text="No Favourite Locations Saved.")
        # Here, we are handling File Errors and Invalid JSON Data.
        except (OSError, json.JSONDecodeError):
            self.favourite_label.config(
                text="Unable to Load Locations.")
# Finally, we are checking whether this Python File is being run directly.
if __name__ == "__main__":
    # We are creating the Main Tkinter Application Window.
    root = tk.Tk()
    # Now, we are creating an Object of the EmilynsWeatherDashboard Class.
    app = EmilynsWeatherDashboard(root)
    # Here, in conclusion, we are keeping the Application Window running using mainloop().
    root.mainloop()
