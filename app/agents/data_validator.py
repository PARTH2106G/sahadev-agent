"""Data validator agent."""

from app.utils.validators import validate_intelligence_payload


class DataValidatorAgent:
    """Validate fused intelligence payload."""

    def run(self, payload: dict) -> dict:
        """Validate payload and return normalized dictionary."""

        normalized = {
            "sensor_reports": payload.get("sensor_reports", []),
            "weather_data": payload.get("weather_data", payload.get("weather_conditions", {})),
            "terrain_data": payload.get("terrain_data", payload.get("terrain_conditions", {})),
            "historical_logs": payload.get("historical_logs", []),
            "surveillance_data": payload.get("surveillance_data", []),
        }
        validate_intelligence_payload(normalized)
        payload["validated"] = True
        return payload
