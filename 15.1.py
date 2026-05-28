import tkinter as tk
from tkinter import messagebox
import requests
from datetime import datetime
import json

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Приложение для отслеживания погоды")
        self.root.geometry("400x450")
        self.root.resizable(False, False)
        
        self.url_geo = 'https://geocoding-api.open-meteo.com/v1/search'
        self.url_weather = 'https://api.open-meteo.com/v1/forecast'
        
        self.create_widgets()
    
    def create_widgets(self):
        title_label = tk.Label(self.root, text="Узнай погоду!", 
                              font=("Helvetica", 24, "bold"))
        title_label.pack(pady=10)
        
        self.city_entry = tk.Entry(self.root, font=("Helvetica", 14), 
                                   width=25, justify="center")
        self.city_entry.pack(pady=10)
        self.city_entry.bind('<Return>', lambda event: self.get_weather())
        
        search_button = tk.Button(self.root, text="Найти погоду", 
                                  font=("Helvetica", 12), 
                                  command=self.get_weather,
                                  bg="#4CAF50", fg="white",
                                  padx=20, pady=5)
        search_button.pack(pady=10)
        
        result_frame = tk.Frame(self.root, bd=2, relief="groove")
        result_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.result_label = tk.Label(result_frame, text="Введите название города",
                                   font=("Helvetica", 12))
        self.result_label.pack(pady=10)
        
        self.temp_label = tk.Label(result_frame, text="", font=("Helvetica", 32, "bold"))
        self.temp_label.pack(pady=20)
        
        self.date_label = tk.Label(self.root, text="", font=("Helvetica", 10))
        self.date_label.pack(pady=5)
        self.update_date_time()
    
    def get_weather(self):
        city = self.city_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Ошибка", "Пожалуйста, введите название города!")
            return
        
        try:
            geo_params = {
                "name": city,
                "count": 1,
                "language": "ru",
                "format": "json"
            }
            geo_response = requests.get(self.url_geo, params=geo_params)
            geo_data = geo_response.json()
            
            if "results" not in geo_data:
                messagebox.showerror("Ошибка", "Город не найден!")
                return
            
            result = geo_data["results"][0]
            latitude = result["latitude"]
            longitude = result["longitude"]
            city_name = result["name"]
            country = result.get("country", "")
            
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m",
                "timezone": "auto"
            }
            weather_response = requests.get(self.url_weather, params=weather_params)
            weather_data = weather_response.json()
            
            current = weather_data["current"]
            temp = current["temperature_2m"]
            
            self.result_label.config(text=f"Погода в {city_name}, {country}")
            self.temp_label.config(text=f"{temp}°C")
            
        except requests.exceptions.RequestException:
            messagebox.showerror("Ошибка", "Проблема с подключением к интернету!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
    
    def update_date_time(self):
        current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        self.date_label.config(text=current_time)
        self.root.after(1000, self.update_date_time)

if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()