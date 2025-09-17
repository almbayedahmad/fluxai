from app.api.v1.extract import router as extract_router
from app.api.v1.health import router as health_router
from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(title="FLUXAI v2.1")
    app.include_router(health_router)
    app.include_router(extract_router)
    return app


app = create_app()
