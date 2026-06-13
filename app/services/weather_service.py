"""Weather data service integration."""

from app.core.logger import get_logger

logger = get_logger(__name__)


class WeatherService:
    """Fetch weather intelligence (simulated/fallback)."""

    def get_weather(self, location: str) -> dict:
        """Return weather context for a location."""

        logger.info("Using fallback weather intelligence for location=%s", location)
        return {"location": location, "condition": "stable", "severity": 25, "anomalies": 0}
