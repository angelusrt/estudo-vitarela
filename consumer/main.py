import os
import json

from kafka import KafkaConsumer
from pymongo import MongoClient
from neo4j import GraphDatabase


KAFKA_BROKER = "kafka:9092"
TOPIC = "sensor-data"

NEO4J_URI = os.getenv("NEO4J_URI", "neo4j://localhost:7687")
NEO4J_AUTH = tuple(os.getenv("NEO4J_AUTH", "neo4j/password").split('/'))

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


def add_nodes(driver, data: dict[str, str]):
    query = """
    WITH split($Name, '_') AS parts

    MERGE (linha:Linha {name: parts[0]})
    MERGE (zona:Zona {name: parts[1]})
    MERGE (maquina:Maquina {name: parts[2]})
    MERGE (sensor:Sensor {name: parts[3]})

    MERGE (linha)-[:CONTEM]->(zona)
    MERGE (zona)-[:CONTEM]->(maquina)
    MERGE (maquina)-[:POSSUI]->(sensor)

    SET sensor += {
        TemplateName: $TemplateName,
        Severity: $Severity,
        CanBeAcknowledged: $CanBeAcknowledged,
        IsAcknowledged: $IsAcknowledged,
        IsAnnotated: $IsAnnotated,
        IsLocked: $IsLocked,
        AreValuesCaptured: $AreValuesCaptured
    }

    CREATE (evento:Evento)

    SET evento += {
        StartTime: $StartTime,
        EndTime: $EndTime,
        AcknowledgedBy: $AcknowledgedBy,
        AcknowledgedDate: $AcknowledgedDate
    }

    CREATE (sensor)-[:GEROU]->(evento)
    """

    driver.execute_query(query, **data)


def main():
    assert type(NEO4J_AUTH) is tuple and len(NEO4J_AUTH) == 2

    print(f"Consuming messages to {TOPIC}...")

    for message in consumer:
        data = message.value

        print(f"Received: {data}")

        try:
            collection.insert_one(data)
            print("Inserted in MongoDB")

            driver = GraphDatabase.driver(NEO4J_URI, auth=NEO4J_AUTH)
            add_nodes(driver, data)

            print("Inserted in Neo4J")
        except Exception as error:
            print(f"Error inserting document: {error}")


if __name__ == "__main__":
    main()
