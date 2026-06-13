"""Intelligence analysis routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.core.exceptions import SAHADEVError
from app.db.schemas import IntelligenceInput, MemoryCreate
from app.services.memory_service import MemoryService
from app.workflows.sahadev_workflow import SAHADEVWorkflow

router = APIRouter(prefix="/intelligence", tags=["intelligence"])
workflow = SAHADEVWorkflow()
memory_service = MemoryService()


@router.post("/analyze")
def analyze_intelligence(payload: IntelligenceInput, db: Session = Depends(get_db_session)) -> dict:
    """Run intelligence workflow and persist report."""

    try:
        report = workflow.run(payload)
        memory_service.store_memory(db, MemoryCreate(category="intelligence_report", content=report, notes=payload.mission_name))
        return report
    except SAHADEVError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
