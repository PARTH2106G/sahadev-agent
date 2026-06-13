"""Prediction agent."""

from app.db.schemas import PredictionInput, PredictionOutput
from app.services.prediction_service import PredictionService


class PredictionAgent:
    """Run predictive analysis."""

    def __init__(self) -> None:
        self.service = PredictionService()

    def run(self, payload: PredictionInput) -> PredictionOutput:
        """Run prediction step."""

        return self.service.generate(payload)
