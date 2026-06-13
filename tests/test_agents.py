"""Agent orchestration tests."""

from app.agents.reflection_agent import ReflectionAgent
from app.db.schemas import IntelligenceInput, PredictionOutput, RecommendationOutput, RiskLevel, ThreatAssessment
from app.workflows.sahadev_workflow import SAHADEVWorkflow


def test_reflection_flags_low_confidence() -> None:
    agent = ReflectionAgent()
    threat = ThreatAssessment(
        threat_score=55,
        risk_level=RiskLevel.medium,
        confidence=50,
        priority_rank=2,
        primary_concern="Signal volatility",
        anomalies=["one"],
    )
    prediction = PredictionOutput(
        mission_success_probability=50,
        resource_sufficiency=55,
        route_risk=45,
        environmental_impact=30,
        failure_points=["No dominant failure point identified"],
        confidence=50,
        model_breakdown={"random_forest": 51, "time_series": 49, "xgboost": 50},
    )
    recommendation = RecommendationOutput(primary_recommendation="Wait")

    reflection = agent.run(threat, prediction, recommendation)

    assert "Low threat confidence" in reflection.weak_evidence
    assert "Low prediction confidence" in reflection.weak_evidence
    assert reflection.prediction_quality < 70


def test_workflow_runs_sequential_pipeline() -> None:
    workflow = SAHADEVWorkflow()
    result = workflow.run(
        IntelligenceInput(
            mission_name="Krishna-1",
            sensor_reports=[{"id": 1}],
            weather_data={"severity": 40, "anomalies": 1},
            terrain_data={"difficulty": 45, "anomalies": 0},
            historical_logs=[{"h": 1}],
            surveillance_data=[{"s": 1}],
            user_reports=[{"u": "note"}],
        )
    )

    assert "threat_assessment" in result
    assert "prediction" in result
    assert "recommendation" in result
    assert "reflection" in result
