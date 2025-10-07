import time, requests
from producer_utils import get_producer, send_to_kafka

producer = get_producer()
# Tamil Nadu bounding box: 8°–13° N, 76°–80° E
while True:
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&minlatitude=8&maxlatitude=13&minlongitude=76&maxlongitude=80&starttime=2025-10-07"
    r = requests.get(url)
    data = r.json().get("features", [])
    for quake in data:
        msg = {
            "type": "earthquake",
            "magnitude": quake["properties"]["mag"],
            "place": quake["properties"]["place"],
            "time": quake["properties"]["time"]
        }
        send_to_kafka(producer, 'earthquake', msg)
        print("Sent EQ:", msg)
    time.sleep(300)
