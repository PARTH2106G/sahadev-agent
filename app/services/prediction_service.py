"""Prediction generation service."""

from app.core.exceptions import PredictionError
from app.core.logger import get_logger
from app.db.schemas import PredictionInput, PredictionOutput
from app.utils.ml_models import MLModelManager

logger = get_logger(__name__)

MIN_CONFIDENCE = 50.0
MAX_CONFIDENCE = 98.0
CONFIDENCE_BASE = 100.0
ANOMALY_PENALTY = 4.0
MODEL_DRIFT_PENALTY = 0.5


class PredictionService:
    """Generate mission predictions from threat context."""

    def __init__(self) -> None:
        self.models = MLModelManager()

    def generate(self, payload: PredictionInput) -> PredictionOutput:
        """Generate probabilistic mission forecasts."""

        try:
            features = [
                payload.threat_score,
                payload.weather_severity,
                payload.terrain_difficulty,
                payload.resource_level,
                float(payload.anomaly_count),
            ]
            model_out = self.models.predict_success(features)
        except Exception as exc:  # pragma: no cover - defensive
            raise PredictionError("Prediction model failure") from exc

        mission_success = model_out["combined"]
        resource_sufficiency = max(0.0, min(100.0, payload.resource_level - (payload.threat_score * 0.25)))
        route_risk = max(0.0, min(100.0, payload.threat_score * 0.8 + payload.terrain_difficulty * 0.2))
        environmental_impact = max(0.0, min(100.0, payload.weather_severity * 0.6 + payload.terrain_difficulty * 0.4))

        failure_points: list[str] = []
        if route_risk > 70:
            failure_points.append("Route exposure exceeds safe threshold")
        if resource_sufficiency < 40:
            failure_points.append("Resource depletion risk is elevated")
        if payload.anomaly_count >= 3:
            failure_points.append("Persistent anomaly cluster could disrupt mission")
        if not failure_points:
            failure_points.append("No dominant failure point identified")

        confidence = max(
            MIN_CONFIDENCE,
            min(
                MAX_CONFIDENCE,
                CONFIDENCE_BASE
                - (
                    payload.anomaly_count * ANOMALY_PENALTY
                    + abs(model_out["random_forest"] - model_out["xgboost"]) * MODEL_DRIFT_PENALTY
                ),
            ),
        )

        output = PredictionOutput(
            mission_success_probability=round(mission_success, 2),
            resource_sufficiency=round(resource_sufficiency, 2),
            route_risk=round(route_risk, 2),
            environmental_impact=round(environmental_impact, 2),
            failure_points=failure_points,
            confidence=round(confidence, 2),
            model_breakdown={k: round(v, 2) for k, v in model_out.items() if k != "combined"},
        )
        logger.info("Prediction generated for mission=%s", payload.mission_name)
        return output
