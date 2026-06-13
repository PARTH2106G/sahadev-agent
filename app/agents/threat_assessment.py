"""Threat assessment agent."""

from app.db.schemas import ThreatAssessment
from app.services.threat_service import ThreatService


class ThreatAssessmentAgent:
    """Run threat assessment calculations."""

    def __init__(self) -> None:
        self.service = ThreatService()

    def run(self, payload: dict) -> ThreatAssessment:
        """Run threat assessment."""

        return self.service.assess(payload)
