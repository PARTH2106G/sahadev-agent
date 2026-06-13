"""Recommendation generation routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.db.schemas import MemoryCreate, PredictionOutput, ThreatAssessment
from app.services.memory_service import MemoryService
from app.services.recommendation_service import RecommendationService

router = APIRouter(prefix="/recommendation", tags=["recommendation"])
service = RecommendationService()
memory_service = MemoryService()


class RecommendationRequest(BaseModel):
    """Request payload for recommendation creation."""

    threat: ThreatAssessment
    prediction: PredictionOutput
    mission_name: str = Field(default="mission")


@router.post("/create")
def create_recommendation(payload: RecommendationRequest, db: Session = Depends(get_db_session)) -> dict:
    """Generate strategic recommendations."""

    try:
        output = service.create(payload.threat, payload.prediction)
        memory_service.store_memory(
            db,
            MemoryCreate(category="recommendation", content=output.model_dump(), notes=payload.mission_name),
        )
        return output.model_dump()
    except Exception as exc:  # pragma: no cover - defensive
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
