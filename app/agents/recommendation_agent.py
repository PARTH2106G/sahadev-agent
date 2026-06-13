"""Recommendation agent."""

from app.db.schemas import PredictionOutput, RecommendationOutput, ThreatAssessment
from app.services.recommendation_service import RecommendationService


class RecommendationAgent:
    """Run recommendation generation."""

    def __init__(self) -> None:
        self.service = RecommendationService()

    def run(self, threat: ThreatAssessment, prediction: PredictionOutput) -> RecommendationOutput:
        """Run recommendation step."""

        return self.service.create(threat, prediction)
