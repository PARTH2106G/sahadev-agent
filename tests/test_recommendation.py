"""Recommendation service tests."""

from app.db.schemas import PredictionOutput, RiskLevel, ThreatAssessment
from app.services.recommendation_service import RecommendationService


def test_recommendation_contains_primary_and_mitigations() -> None:
    service = RecommendationService()
    threat = ThreatAssessment(
        threat_score=82,
        risk_level=RiskLevel.high,
        confidence=88,
        priority_rank=1,
        primary_concern="Multiple anomalies detected",
        anomalies=["a1", "a2"],
    )
    prediction = PredictionOutput(
        mission_success_probability=44,
        resource_sufficiency=42,
        route_risk=78,
        environmental_impact=66,
        failure_points=["Route exposure exceeds safe threshold"],
        confidence=75,
        model_breakdown={"random_forest": 40, "time_series": 45, "xgboost": 47},
    )

    rec = service.create(threat, prediction)

    assert rec.primary_recommendation
    assert len(rec.risk_mitigation) >= 2
    assert any("resupply" in item.lower() for item in rec.resource_optimization)
