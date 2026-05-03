from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.api.v1.api_router import register_routes
from src.infra.consumer_manager import ConsumerManager
from src.consumers.cleaning_consumer import CleaningConsumer
from src.consumers.notification_consumer import NotificationConsumer
from src.consumers.ingestion_consumer import IngestionConsumer

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     print("🚀 App starting...")

#     # Start background consumer
#     def start_consumer():
#         consumer = KafkaConsumerService("raw-document-ingested")
#         consumer.consume()

#     thread = threading.Thread(target=start_consumer)
#     thread.daemon = True
#     thread.start()

#     yield  # 👈 app runs here

#     print("🛑 App shutting down...")

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 App starting...")
    manager = ConsumerManager()
    
    # Register multiple consumers with different topics/groups
    manager.start_consumer(CleaningConsumer())
    manager.start_consumer(NotificationConsumer())
    manager.start_consumer(IngestionConsumer())
    
    yield
    print("🛑 App shutting down...")
    manager.stop_all()

app = FastAPI(lifespan=lifespan)
register_routes(app)

@app.get("/")
def health():
    return {"message": "API is running 🚀"}