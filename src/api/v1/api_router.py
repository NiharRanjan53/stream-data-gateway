from fastapi import FastAPI

from src.api.v1.routes.upload_files import router as upload_router


def register_routes(app: FastAPI):
    app.include_router(
        upload_router,
        prefix="/api/v1",           # base path
        tags=["Upload"]             # for Swagger grouping
    )