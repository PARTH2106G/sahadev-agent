"""Service for intelligence collection and fusion."""

from datetime import datetime, timezone

from app.core.logger import get_logger
from app.db.schemas import IntelligenceInput
from app.utils.validators import validate_intelligence_payload

logger = get_logger(__name__)


class IntelligenceService:
    """Collect and fuse intelligence sources."""

    def analyze(self, payload: IntelligenceInput) -> dict:
        """Build unified situational assessment."""

        data = payload.model_dump()
        validate_intelligence_payload(data)

        source_sizes = {
            "sensor_reports": len(payload.sensor_reports),
            "historical_logs": len(payload.historical_logs),
            "surveillance_data": len(payload.surveillance_data),
            "user_reports": len(payload.user_reports),
        }
        fused_summary = {
            "mission_name": payload.mission_name,
            "sources": source_sizes,
            "weather_conditions": payload.weather_data,
            "terrain_conditions": payload.terrain_data,
            "assessment_time": datetime.now(timezone.utc).isoformat(),
            "assessment": "Unified assessment generated from multi-source intelligence",
        }

        logger.info("Intelligence fusion completed for mission=%s", payload.mission_name)
        return fused_summary
