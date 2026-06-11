import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    city = city_entry.get()
    if not city:
        messagebox.showerror("Error", "Please enter a city name!")
        return

    # Using a demonstration API key (Note: You may need your own from openweathermap.org)
    api_key = "85a539951c8a14b1c1e95e4e3e3cf9ad"  
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data["cod"] == 200:
            city_name = data["name"]
            country = data["sys"]["country"]
            temp = data["main"]["temp"]
            weather_desc = data["weather"][0]["description"].title()
            humidity = data["main"]["humidity"]

            result_label.config(text=f"{city_name}, {country}")
            temp_label.config(text=f"{temp}°C")
            desc_label.config(text=f"Condition: {weather_desc}")
            humidity_label.config(text=f"Humidity: {humidity}%")
        else:
            messagebox.showerror("Error", f"City '{city}' not found.")
            
    except Exception as e:
        messagebox.showerror("Error", "Failed to connect to the server.")

# ---- GUI Setup ----
root = tk.Tk()
root.title("Weather App")
root.geometry("350x400")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="Live Weather App", font=("Arial", 18, "bold"), bg="#f0f0f0")
title_label.pack(pady=15)

city_entry = tk.Entry(root, font=("Arial", 14), width=20, justify="center")
city_entry.pack(pady=5)

search_btn = tk.Button(root, text="Search Weather", font=("Arial", 11, "bold"), bg="#4CAF50", fg="white", command=get_weather)
search_btn.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), bg="#f0f0f0")
result_label.pack(pady=5)

temp_label = tk.Label(root, text="", font=("Arial", 32, "bold"), fg="#ff5722", bg="#f0f0f0")
temp_label.pack(pady=5)

desc_label = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="#f0f0f0")
desc_label.pack(pady=5)

humidity_label = tk.Label(root, text="", font=("Arial", 12), bg="#f0f0f0")
humidity_label.pack(pady=5)

root.mainloop()