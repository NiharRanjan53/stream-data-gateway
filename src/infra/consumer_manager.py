import threading
import logging

logger = logging.getLogger(__name__)

class ConsumerManager:
    def __init__(self):
        self._threads = []

    def start_consumer(self, consumer_instance):
        """
        Takes a consumer class instance and runs its .consume() method 
        in a separate background thread.
        """
        thread = threading.Thread(
            target=consumer_instance.consume, 
            name=f"Thread-{consumer_instance.topic}",
            daemon=True
        )
        thread.start()
        self._threads.append(thread)
        print(f"✅ Started background thread for topic: {consumer_instance.topic}")

    def stop_all(self):
        # In a real-world scenario, you'd implement graceful shutdown here
        print("🛑 Stopping all background consumer threads...")