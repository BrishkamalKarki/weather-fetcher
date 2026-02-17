# 🌤️ Weather Fetcher
-----
This is a real-time Command Line Interface (CLI) tool that fetches live weather data based on geographic coordinates by taking the name of the place from the user. This project focuses on **API Integration**, **JSON Data Manipulation**, and **Asynchronous-style UX** in the terminal.

## 🚀 Features
* **Live API Integration:** Connects to OpenWeatherMap REST API for real-time weather info.
* **Automatic Geolocation:** Fetches weather based on system-provided latitude and longitude.
* **Terminal UI (TUI):** Utilizes `colorama` for a color-coded, attractive looks.
* **Robust Error Handling:** Manages HTTP status codes (200, 404) and connection exceptions gracefully.

## ⚙️Technical Stack
* **Language:** Python
* **Networking:** `requests` library for HTTP methods.
* **UI/UX:** `colorama` for styled terminal output.
* **Data Format:** JSON (JavaScript Object Notation).
-----
## 🔑 Prerequisites

Before running the application, you need to set up your API credentials:

**Get an API Key:** Register for a free account at [OpenWeatherMap](https://openweathermap.org/api) and generate an API key.     
**Add your key to the main.py in this line:**

```python
        url_to_be_requested: str=f'https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&units={unit_for_measurement}&appid={"enterYourApiKey"}'
```
-----
## 🛠️ Installation
###### Clone the Project
```bash
git clone https://github.com/BrishkamalKarki/weather-fetcher.git
cd weather-fetcher
```
###### Install Dependencies
```bash
pip install colorama requests
```
###### Run the Weather API
```bash
python main.py
```
-----
## 👤 Author
**Brishkamal Karki A.K.A Karna Raj Karki**

-----
