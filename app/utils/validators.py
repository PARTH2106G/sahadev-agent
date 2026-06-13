"""Validation helpers."""

from app.core.exceptions import ValidationError


REQUIRED_KEYS = ("sensor_reports", "weather_data", "terrain_data", "historical_logs", "surveillance_data")


def validate_intelligence_payload(payload: dict) -> None:
    """Validate minimum intelligence input requirements."""

    missing = [key for key in REQUIRED_KEYS if key not in payload]
    if missing:
        raise ValidationError(f"Missing required intelligence sections: {', '.join(missing)}")
