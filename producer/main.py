import json
import random
import time
from datetime import datetime, timezone
from kafka import KafkaProducer


KAFKA_BROKER = "kafka:9092"
TOPIC = "sensor-data"


producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)


def generate_sensor_data():
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device_id": "PLC-001",
        "sensor_id": "SENSOR-001",
        "temperature": round(random.gauss(70, 2), 2),
        "pressure": round(random.gauss(3.2, 0.1), 2),
        "vibration": round(random.gauss(0.5, 0.05), 3),
    }


def main():
    print(f"Producing messages to {TOPIC}...")

    while True:
        data = generate_sensor_data()

        producer.send(TOPIC, value=data)
        producer.flush()

        print(data)

        time.sleep(10)


if __name__ == "__main__":
    main()
