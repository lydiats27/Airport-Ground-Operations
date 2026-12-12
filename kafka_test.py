from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "airport_events",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="earliest",
    consumer_timeout_ms=10000,
    value_deserializer=lambda x: x.decode("utf-8")
)

print("Connected to Airport Kafka!")
print("Reading events...\n")

for message in consumer:
    print(message.value)

consumer.close()
