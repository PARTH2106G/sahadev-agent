"""Recommendation generation service."""

from app.core.logger import get_logger
from app.db.schemas import PredictionOutput, RecommendationOutput, ThreatAssessment

logger = get_logger(__name__)


class RecommendationService:
    """Generate strategic recommendations."""

    def create(self, threat: ThreatAssessment, prediction: PredictionOutput) -> RecommendationOutput:
        """Build recommendation set from threat and prediction outputs."""

        if threat.threat_score >= 80:
            primary = "Adopt Route B and deploy counter-surveillance team before movement"
        elif threat.threat_score >= 50:
            primary = "Proceed with controlled advance and real-time anomaly monitoring"
        else:
            primary = "Proceed with mission as planned and maintain standard monitoring"

        alternatives = [
            "Delay mission window by 2 hours to reduce environmental uncertainty",
            "Split convoy assets across two staggered paths",
        ]

        mitigation = [
            "Increase ISR coverage near high-risk terrain sectors",
            "Add reserve communications link for contingency routing",
        ]
        if prediction.route_risk > 70:
            mitigation.append("Pre-clear Route B with drone reconnaissance")

        optimization = [
            "Reallocate 15% reserve fuel to frontline support units",
            "Reduce non-essential payload to improve mobility efficiency",
        ]
        if prediction.resource_sufficiency < 50:
            optimization.append("Trigger rapid resupply protocol before deployment")

        response = RecommendationOutput(
            primary_recommendation=primary,
            alternative_plans=alternatives,
            risk_mitigation=mitigation,
            resource_optimization=optimization,
        )
        logger.info("Recommendation generated for risk=%s", threat.risk_level)
        return response
