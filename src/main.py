from fastapi import FastAPI
from src.api.v1.api_router import register_routes


app = FastAPI()
register_routes(app)

@app.get("/")
def health():
    return {"message": "API is running 🚀"}