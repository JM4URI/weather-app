# Weather App 🌦️

Aplicación de escritorio en **Python + Tkinter** para consultar el clima en tiempo real usando la API de [OpenWeatherMap](https://openweathermap.org/).

## 🚀 Características
- Interfaz gráfica construida con Tkinter y ttk.
- Consulta del clima actual por ciudad (temperatura, humedad, viento y descripción).
- Manejo de errores en caso de ciudades inválidas o problemas de conexión.
- Estilo visual inspirado en el tema "Dracula".

## 🛠️ Tecnologías
- Python 3
- Tkinter / ttk
- Requests
- python-dotenv (para manejo de API Key)

## ⚙️ Instalación
1. Clona este repositorio:
   ```bash
   git clone https://github.com/tu-usuario/weather-app.git
   cd weather-app

2. Instala las dependencias necesarias:
    ```bash
    pip install -r requirements.txt 
    or
    py -m pip install -r requirements.txt

3. Copia el archivo .env.example a .env y coloca tu API Key:
    cp .env.example .env

4. Ejecuta la aplicación:
    python main.py

![Clima Ciudad de México](image.png)
