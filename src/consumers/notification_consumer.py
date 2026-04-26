from kafka import KafkaConsumer
import json

    
class NotificationConsumer:
    topic = "mro-notifications"

    def __init__(self, group_id: str = "mro-group"):
        self.consumer = KafkaConsumer(
            self.topic,
            bootstrap_servers="localhost:9092",
            group_id=group_id,
            auto_offset_reset="earliest",
            value_deserializer=lambda m: json.loads(m.decode("utf-8"))
        )

    def consume(self):
        print("🚀 Consumer started... waiting for messages...\n")

        for message in self.consumer:
            print("📩 Received Event:")
            print(message.value)
            print("-" * 50)