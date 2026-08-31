import json
import time
import helper

from kafka import KafkaProducer


KAFKA_BROKER = "kafka:9092"
TOPIC = "sensor-data"


producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
)


def main():
    print(f"Producing messages to {TOPIC}...")

    while True:
        data = helper.generate_sensor_data()

        producer.send(TOPIC, value=data)
        producer.flush()

        print(data)

        time.sleep(10)


if __name__ == "__main__":
    main()
