import tkinter as tk
from tkinter import messagebox, ttk
import requests
import os
from dotenv import load_dotenv

# Constantes
PLACEHOLDER_TEXT = "Enter a city..."
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


class WeatherLogic:
    """Clase encargada de manejar la lógica de obtención de datos del clima desde OpenWeatherMap."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_weather_data(self, city: str) -> dict:
        """
        Obtiene los datos del clima para una ciudad usando OpenWeatherMap.
        Retorna un diccionario con los datos o un diccionario con 'error' en caso de excepción.
        """
        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }
        try:
            response = requests.get(BASE_URL, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            return {"error": str(e)}


class WeatherApp(tk.Tk):
    """Aplicación gráfica Tkinter para mostrar el clima de una ciudad."""

    def __init__(self, weather_logic: WeatherLogic):
        super().__init__()
        self.weather_logic = weather_logic

        # Configuración de la ventana
        self.title("Weather App")
        self.geometry("400x500")

        # Paleta de colores (tema Dracula)
        self.background = '#282a36'
        self.current_line = '#44475a'
        self.foreground = '#f8f8f2'
        self.comment = '#6272a4'
        self.cyan = '#8be9fd'
        self.green = '#50fa7b'
        self.orange = '#ffb86c'
        self.pink = '#ff79c6'
        self.purple = '#bd93f9'
        self.red = '#ff5555'
        self.yellow = '#f1fa8c'

        self.configure(background=self.background)

        # Estilos
        self.style = ttk.Style(self)
        self.style.theme_use('clam')
        self.style.configure('.', background=self.background, foreground=self.foreground)
        self.style.configure('TLabel', background=self.background, foreground=self.foreground, font=('Arial', 12))
        self.style.configure('TButton', background=self.purple, foreground=self.foreground, font=('Arial', 12, 'bold'))
        self.style.map('TButton', background=[('active', self.pink)])
        self.style.configure('TEntry', fieldbackground=self.current_line, foreground=self.foreground,
                             insertcolor=self.foreground, font=('Arial', 14))
        self.style.configure('Title.TLabel', font=('Arial', 18, 'bold'), foreground=self.cyan)
        self.style.configure('Header.TLabel', font=('Arial', 16, 'bold'), foreground=self.purple)
        self.style.configure('Data.TLabel', font=('Arial', 12), foreground=self.foreground)

        # Frame principal
        self.main_frame = ttk.Frame(self, padding=20)
        self.main_frame.pack(expand=True, fill=tk.BOTH)

        self.title_label = ttk.Label(self.main_frame, text="Weather App", style='Title.TLabel')
        self.title_label.pack(pady=10)

        # Entrada de ciudad
        self.city_entry = ttk.Entry(self.main_frame, width=25)
        self.city_entry.pack(pady=10)
        self.city_entry.insert(0, PLACEHOLDER_TEXT)
        self.city_entry.configure(foreground=self.comment)
        self.city_entry.bind("<FocusIn>", self.clear_placeholder)
        self.city_entry.bind("<FocusOut>", self.add_placeholder)

        # Botón obtener clima
        self.get_weather_button = ttk.Button(self.main_frame, text="Get Weather",
                                             command=self.display_weather, width=20)
        self.get_weather_button.pack(pady=10)

        # Frame clima
        self.weather_frame = ttk.Frame(self.main_frame, padding=10)
        self.weather_frame.pack(pady=20, expand=True, fill=tk.BOTH)

        self.city_name_label = ttk.Label(self.weather_frame, text="", style='Header.TLabel')
        self.city_name_label.pack(pady=5)

        self.temp_label = ttk.Label(self.weather_frame, text="", font=('Arial', 24, 'bold'), foreground=self.orange)
        self.temp_label.pack()

        self.desc_label = ttk.Label(self.weather_frame, text="", font=('Arial', 12, 'italic'), foreground=self.yellow)
        self.desc_label.pack()

        # Detalles extra (humedad, viento)
        self.details_frame = ttk.Frame(self.weather_frame, padding=10)
        self.details_frame.pack(pady=10)

        self.humidity_label = ttk.Label(self.details_frame, text="", style='Data.TLabel')
        self.humidity_label.grid(row=0, column=0, padx=10, pady=5)

        self.wind_label = ttk.Label(self.details_frame, text="", style='Data.TLabel')
        self.wind_label.grid(row=0, column=1, padx=10, pady=5)

    def clear_placeholder(self, event):
        """Borra el texto placeholder si el usuario hace clic en la entrada."""
        if self.city_entry.get() == PLACEHOLDER_TEXT:
            self.city_entry.delete(0, tk.END)
            self.city_entry.configure(foreground=self.foreground)

    def add_placeholder(self, event):
        """Restaura el placeholder si el campo está vacío."""
        if not self.city_entry.get():
            self.city_entry.insert(0, PLACEHOLDER_TEXT)
            self.city_entry.configure(foreground=self.comment)

    def display_weather(self):
        """Obtiene y muestra los datos del clima para la ciudad ingresada."""
        city = self.city_entry.get()
        if city and city != PLACEHOLDER_TEXT:
            weather_data = self.weather_logic.get_weather_data(city)
            if "error" in weather_data:
                messagebox.showerror("Error",
                                     f"Could not fetch weather data for \"{city}\".\nError: {weather_data['error']}")
            elif weather_data.get("cod") != 200:
                messagebox.showerror("Error",
                                     f"Could not fetch weather data for \"{city}\".\nReason: {weather_data.get('message', 'Unknown error')}")
            else:
                self.update_weather_display(weather_data)
        else:
            messagebox.showwarning("Input Required", "Please enter a city name.")

    def update_weather_display(self, data: dict):
        """Actualiza los labels con la información del clima."""
        city = data['name']
        weather_desc = data['weather'][0]['description'].title()
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']

        self.city_name_label.config(text=city)
        self.temp_label.config(text=f"{temp:.1f}°C")
        self.desc_label.config(text=weather_desc)
        self.humidity_label.config(text=f"Humidity: {humidity}%")
        self.wind_label.config(text=f"Wind: {wind_speed} m/s")


if __name__ == "__main__":
    load_dotenv()
    API_KEY = os.getenv("API_KEY")
    if not API_KEY:
        messagebox.showerror("API Key Error",
                             "API_KEY not found in .env file. Please create a .env file and add your API_KEY.")
    else:
        weather_logic = WeatherLogic(api_key=API_KEY)
        app = WeatherApp(weather_logic=weather_logic)
        app.mainloop()
