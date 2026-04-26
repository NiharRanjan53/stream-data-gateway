from abc import ABC, abstractmethod
from kafka import KafkaConsumer
import json
import logging

class BaseConsumer(ABC):
    def __init__(self, topic: str, group_id: str):
        self.topic = topic
        self.group_id = group_id
        self.consumer = KafkaConsumer(
            self.topic,
            bootstrap_servers="localhost:9092",
            group_id=self.group_id,
            auto_offset_reset="earliest",
            value_deserializer=lambda m: json.loads(m.decode("utf-8"))
        )

    @abstractmethod
    def handle_message(self, data: dict):
        """Each specific consumer must implement this logic"""
        pass

    def consume(self):
        print(f"🚀 Started {self.__class__.__name__} on topic: {self.topic}")
        try:
            for message in self.consumer:
                print(f"📩 [{self.topic}] Event Received")
                self.handle_message(message.value)
        except Exception as e:
            print(f"❌ Error in {self.topic} consumer: {e}")