import os
import json
import time

from kafka import KafkaConsumer
from pymongo import MongoClient


KAFKA_BROKER = "kafka:9092"
TOPIC = "sensor-data"

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongodb:27017")
MONGO_DATABASE = os.getenv("MONGO_DATABASE", "sensors")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "readings")


mongo_client = MongoClient(MONGO_URI)
db = mongo_client[MONGO_DATABASE]
collection = db[MONGO_COLLECTION]


consumer = KafkaConsumer(
    "sensor-data",
    bootstrap_servers=KAFKA_BROKER,
    value_deserializer=lambda value: json.loads(value.decode("utf-8")) if value else None,
    group_id="mongodb-ingestion",
    auto_offset_reset="earliest",
)


def main():
    print(f"Consuming messages to {TOPIC}...")

    for message in consumer:
        data = message.value

        print(f"Received: {data}")

        try:
            collection.insert_one(data)
            print(f"Inserted: {data}")

        except Exception as error:
            print(f"Error inserting document: {error}")


if __name__ == "__main__":
    main()
