from kafka import KafkaProducer
import json


class KafkaProducerService:

    def __init__(self, broker: str = "localhost:9092"):
        self.producer = KafkaProducer(
            bootstrap_servers=broker,
            value_serializer=lambda v: json.dumps(v, default=str).encode("utf-8")
        )

    def send_event(self, topic: str, event: dict):
        self.producer.send(topic, event)
        self.producer.flush()