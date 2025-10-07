import os, time, requests
from producer_utils import get_producer, send_to_kafka
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
LAT = os.getenv("LAT")
LON = os.getenv("LON")
producer = get_producer()

URL = f"https://api.openweathermap.org/data/2.5/weather?lat={LAT}&lon={LON}&appid={API_KEY}&units=metric"

while True:
    r = requests.get(URL)
    data = r.json()
    msg = {
        "type": "weather",
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "city": data["name"],
        "timestamp": data["dt"]
    }
    send_to_kafka(producer, 'weather', msg)
    print("Sent weather:", msg)
    time.sleep(600)
