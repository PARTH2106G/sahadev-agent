"""History retrieval routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.services.memory_service import MemoryService

router = APIRouter(prefix="/history", tags=["history"])
memory_service = MemoryService()


@router.get("")
def get_history(limit: int = 50, db: Session = Depends(get_db_session)) -> list[dict]:
    """Return historical intelligence memory."""

    return [item.model_dump() for item in memory_service.get_history(db=db, limit=limit)]
