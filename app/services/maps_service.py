"""Map and route intelligence service."""

from app.core.logger import get_logger

logger = get_logger(__name__)


class MapsService:
    """Provide route and terrain context."""

    def get_route_risk(self, start: str, end: str) -> dict:
        """Return route risk intelligence."""

        logger.info("Using fallback map intelligence from %s to %s", start, end)
        return {"start": start, "end": end, "route": "Route B", "difficulty": 40, "exposure": 35}
