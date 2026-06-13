"""Reflection agent following LangGraph reflection pattern."""

from app.db.schemas import PredictionOutput, RecommendationOutput, ReflectionOutput, ThreatAssessment


class ReflectionAgent:
    """Reassess outputs and flag weak evidence."""

    def run(self, threat: ThreatAssessment, prediction: PredictionOutput, recommendation: RecommendationOutput) -> ReflectionOutput:
        """Evaluate and refine conclusions."""

        weak_evidence: list[str] = []
        if threat.confidence < 60:
            weak_evidence.append("Low threat confidence")
        if prediction.confidence < 60:
            weak_evidence.append("Low prediction confidence")
        if len(prediction.failure_points) > 2:
            weak_evidence.append("Multiple possible failure points")

        quality = max(0.0, min(100.0, (threat.confidence + prediction.confidence) / 2 - len(weak_evidence) * 8))
        reassessment = "Conclusions remain stable" if not weak_evidence else "Conclusions adjusted due to weak evidence"

        refined = recommendation.primary_recommendation
        if weak_evidence:
            refined = f"{recommendation.primary_recommendation}. Add additional recon before execution."

        return ReflectionOutput(
            prediction_quality=round(quality, 2),
            weak_evidence=weak_evidence,
            reassessment=reassessment,
            refined_recommendation=refined,
        )
