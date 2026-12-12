import json
import random
import time
import uuid
from datetime import datetime, timezone
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda x: json.dumps(x).encode("utf-8")
)

flights = ["AI101", "SG404", "UK303", "6E202"]
stands = ["A01", "A02", "B01", "B02"]

operations = [
    "aircraft_arrival",
    "baggage_handling",
    "ground_servicing",
    "passenger_boarding",
    "turnaround_complete"
]

print("Connected to Airport Kafka!")

while True:
    event = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "flight_id": random.choice(flights),
        "stand_id": random.choice(stands),
        "operation": random.choice(operations),
        "duration_minutes": random.randint(5, 45),
        "staff_count": random.randint(2, 12),
        "baggage_carts": random.randint(1, 5),
        "delay_minutes": random.randint(0, 30),
        "simulated": True
    }

    producer.send("airport_events", event)
    producer.flush()

    print("SENT:", json.dumps(event), flush=True)

    time.sleep(0.5)