import os, time, requests
from producer_utils import get_producer, send_to_kafka
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OPENAQ_API_KEY")
STATE = os.getenv("STATE")
producer = get_producer()

url = f"https://api.openaq.org/v2/latest?country_id=IN&city={STATE}"
while True:
    r = requests.get(url)
    results = r.json().get("results", [])
    for res in results:
        for m in res["measurements"]:
            msg = {
                "type": "airquality",
                "location": res["location"],
                "parameter": m["parameter"],
                "value": m["value"],
                "unit": m["unit"],
                "timestamp": m["lastUpdated"]
            }
            send_to_kafka(producer, 'airquality', msg)
            print("Sent AQ:", msg)
    time.sleep(600)
