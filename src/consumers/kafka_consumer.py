from kafka import KafkaConsumer
import json


class KafkaConsumerService:

    def __init__(self, topic: str, group_id: str = "mro-group"):
        self.consumer = KafkaConsumer(
            topic,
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


# if __name__ == "__main__":
#     consumer = KafkaConsumerService(topic="raw-document-ingested")
#     consumer.consume()