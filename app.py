import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv('API_KEY')

class WeatherReport:
    def __init__(self, city, temp_c, description, humidity):
        self.city = city
        self.temp_c = temp_c
        self.description = description
        self.humidity = humidity

    def show(self):
        print('-' * 35)
        print(f'City: {self.city}')
        print(f'Temperature: {self.temp_c} C')
        print(f'Weather: {self.description}')
        print(f'Humidity: {self.humidity}%')
        print('-' * 35)

def fetch_weather(city):
    if not API_KEY:
        print('Error: API_KEY not found in .env')
        return None
    url = 'https://api.openweathermap.org/data/2.5/weather'
    r = requests.get(url, params={'q': city, 'appid': API_KEY, 'units': 'metric'}, timeout=15)
    if r.status_code != 200:
        print('Status:', r.status_code, r.text)
        return None
    d = r.json()
    return WeatherReport(d['name'], d['main']['temp'], d['weather'][0]['description'], d['main']['humidity'])

if __name__ == '__main__':
    city = input('City: ').strip()
    rep = fetch_weather(city)
    if rep:
        rep.show()
