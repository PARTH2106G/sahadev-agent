"""Prediction generation routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.db.schemas import MemoryCreate, PredictionInput
from app.services.memory_service import MemoryService
from app.services.prediction_service import PredictionService

router = APIRouter(prefix="/prediction", tags=["prediction"])
service = PredictionService()
memory_service = MemoryService()


@router.post("/generate")
def generate_prediction(payload: PredictionInput, db: Session = Depends(get_db_session)) -> dict:
    """Generate prediction and persist output."""

    prediction = service.generate(payload)
    memory_service.store_memory(db, MemoryCreate(category="prediction", content=prediction.model_dump(), notes=payload.mission_name))
    return prediction.model_dump()
