"""Data validator agent."""

from app.utils.validators import validate_intelligence_payload


class DataValidatorAgent:
    """Validate fused intelligence payload."""

    def run(self, payload: dict) -> dict:
        """Validate payload and return normalized dictionary."""

        validate_intelligence_payload(payload)
        payload["validated"] = True
        return payload
