import json
import uuid
import sys
import os
from kafka import KafkaConsumer

# Add the project root to the python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.events.processing_events import DataCleanedEvent, MroIngestionFailedEvent

def start_monitor():
    topics = ["mro-status-updates", "mro-data-cleaned"]
    unique_group = f"monitor-debug-{uuid.uuid4()}"

    consumer = KafkaConsumer(
        *topics,
        bootstrap_servers="localhost:9092",
        auto_offset_reset="earliest",
        group_id=unique_group,
        # Ensure we catch JSON decode errors here
        value_deserializer=lambda m: json.loads(m.decode("utf-8")) if m else None
    )

    print(f"📡 Schema-Validated Monitor Active on: {topics}\n")

    for message in consumer:
        raw_data = message.value
        
        if not isinstance(raw_data, dict):
            print(f"⚠️  NON-JSON MESSAGE: Likely sent as str() instead of .model_dump()")
            print(f"Content: {raw_data}")
            print("-" * 50)
            continue

        event_type = raw_data.get("event_type")

        try:
            if event_type == "DataCleaned":
                event = DataCleanedEvent(**raw_data)
                print(f"✅ SUCCESS | Job: {event.job_id}")
                print(f"📂 Files: {event.cleaned_files}")
            
            elif event_type == "MroIngestionFailed":
                event = MroIngestionFailedEvent(**raw_data)
                print(f"❌ FAILURE | Job: {event.job_id}")
                for err in event.errors:
                    print(f"   - {err.get('file')}: {err.get('reason')}")
            
            else:
                print(f"❓ Unknown Event Type: {event_type}")

        except Exception as e:
            print(f"⚠️  SCHEMA VALIDATION ERROR")
            print(f"Error: {e}")
            print(f"Data: {raw_data}")
        
        print("-" * 50)

if __name__ == "__main__":
    start_monitor()