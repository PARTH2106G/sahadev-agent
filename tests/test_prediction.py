"""Prediction service tests."""

from app.db.schemas import PredictionInput
from app.services.prediction_service import PredictionService


def test_prediction_output_ranges() -> None:
    service = PredictionService()
    result = service.generate(
        PredictionInput(
            mission_name="Alpha",
            threat_score=68,
            weather_severity=55,
            terrain_difficulty=50,
            resource_level=72,
            anomaly_count=2,
        )
    )

    assert 0 <= result.mission_success_probability <= 100
    assert 0 <= result.resource_sufficiency <= 100
    assert 0 <= result.route_risk <= 100
    assert isinstance(result.failure_points, list)
    assert set(result.model_breakdown.keys()) == {"random_forest", "time_series", "xgboost"}
