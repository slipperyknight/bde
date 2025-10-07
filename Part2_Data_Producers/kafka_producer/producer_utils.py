import json
import os
from kafka import KafkaProducer
from dotenv import load_dotenv

load_dotenv()

def get_producer():
    return KafkaProducer(
        bootstrap_servers='localhost:9092',
        value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

def send_to_kafka(producer, topic, message):
    producer.send(topic, message)
    producer.flush()
