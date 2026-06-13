"""Intelligence collector agent."""

from app.db.schemas import IntelligenceInput
from app.services.intelligence_service import IntelligenceService


class IntelligenceCollectorAgent:
    """Collect and fuse mission intelligence."""

    def __init__(self) -> None:
        self.service = IntelligenceService()

    def run(self, payload: IntelligenceInput) -> dict:
        """Execute intelligence collection step."""

        return self.service.analyze(payload)
