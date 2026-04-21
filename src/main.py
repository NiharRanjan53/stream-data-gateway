from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.api.v1.api_router import register_routes
from src.consumers.kafka_consumer import KafkaConsumerService
import threading

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 App starting...")

    # Start background consumer
    def start_consumer():
        consumer = KafkaConsumerService("raw-document-ingested")
        consumer.consume()

    thread = threading.Thread(target=start_consumer)
    thread.daemon = True
    thread.start()

    yield  # 👈 app runs here

    print("🛑 App shutting down...")

app = FastAPI(lifespan=lifespan)
register_routes(app)

@app.get("/")
def health():
    return {"message": "API is running 🚀"}