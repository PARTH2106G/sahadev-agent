"""Dashboard routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db_session
from app.services.memory_service import MemoryService

router = APIRouter(prefix="/dashboard", tags=["dashboard"])
memory_service = MemoryService()


@router.get("")
def get_dashboard(db: Session = Depends(get_db_session)) -> dict:
    """Return dashboard metrics."""

    return memory_service.get_dashboard(db).model_dump()
