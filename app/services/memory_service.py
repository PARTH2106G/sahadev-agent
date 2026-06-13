"""Persistence and historical analytics service."""

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.logger import get_logger
from app.db.models import Memory, Mission, Prediction, Recommendation
from app.db.schemas import DashboardResponse, HistoryItem, MemoryCreate, MissionCreate

logger = get_logger(__name__)


class MemoryService:
    """Store and query long-term mission memory."""

    def create_mission(self, db: Session, mission_data: MissionCreate) -> Mission:
        """Create mission record."""

        mission = Mission(name=mission_data.name, threat_score=mission_data.threat_score, risk_level=mission_data.risk_level.value)
        db.add(mission)
        db.commit()
        db.refresh(mission)
        return mission

    def store_memory(self, db: Session, payload: MemoryCreate) -> Memory:
        """Store generic memory payload."""

        record = Memory(category=payload.category, content=payload.content, notes=payload.notes)
        db.add(record)
        db.commit()
        db.refresh(record)
        return record

    def get_history(self, db: Session, limit: int = 50) -> list[HistoryItem]:
        """Return recent memory history."""

        query = select(Memory).order_by(Memory.created_at.desc()).limit(limit)
        records = db.scalars(query).all()
        return [HistoryItem.model_validate(item) for item in records]

    def get_dashboard(self, db: Session) -> DashboardResponse:
        """Return dashboard aggregate metrics."""

        total_missions = db.scalar(select(func.count()).select_from(Mission)) or 0
        avg_threat_score = db.scalar(select(func.avg(Mission.threat_score))) or 0.0
        high_risk_missions = db.scalar(select(func.count()).select_from(Mission).where(Mission.risk_level.in_(["HIGH", "CRITICAL"]))) or 0
        avg_prediction_confidence = db.scalar(select(func.avg(Prediction.confidence))) or 0.0
        recent_recommendations = db.scalar(select(func.count()).select_from(Recommendation)) or 0

        dashboard = DashboardResponse(
            total_missions=int(total_missions),
            avg_threat_score=round(float(avg_threat_score), 2),
            high_risk_missions=int(high_risk_missions),
            avg_prediction_confidence=round(float(avg_prediction_confidence), 2),
            recent_recommendations=int(recent_recommendations),
        )
        logger.info("Dashboard metrics computed")
        return dashboard
