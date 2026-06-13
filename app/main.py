"""FastAPI application entrypoint."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes.dashboard import router as dashboard_router
from app.api.routes.history import router as history_router
from app.api.routes.intelligence import router as intelligence_router
from app.api.routes.prediction import router as prediction_router
from app.api.routes.recommendation import router as recommendation_router
from app.config import get_settings
from app.core.logger import configure_logging
from app.db.database import init_db

settings = get_settings()
configure_logging(settings.log_level)


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Initialize resources on app lifecycle start."""

    init_db()
    yield


app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)
app.include_router(intelligence_router)
app.include_router(prediction_router)
app.include_router(recommendation_router)
app.include_router(history_router)
app.include_router(dashboard_router)


@app.get("/")
def root() -> dict:
    """Health endpoint."""

    return {"service": settings.app_name, "status": "ok"}
