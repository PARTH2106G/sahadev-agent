"""Threat scoring service."""

from app.core.logger import get_logger
from app.db.schemas import RiskLevel, ThreatAssessment

logger = get_logger(__name__)

WEATHER_WEIGHT = 0.4
TERRAIN_WEIGHT = 0.3
ANOMALY_WEIGHT = 6


class ThreatService:
    """Calculate threat scores and risk levels."""

    def assess(self, fused_intelligence: dict) -> ThreatAssessment:
        """Create threat assessment from fused intelligence."""

        weather = fused_intelligence.get("weather_conditions", {})
        terrain = fused_intelligence.get("terrain_conditions", {})
        sources = fused_intelligence.get("sources", {})

        weather_severity = float(weather.get("severity", 20))
        terrain_difficulty = float(terrain.get("difficulty", 20))
        anomaly_count = int(weather.get("anomalies", 0)) + int(terrain.get("anomalies", 0))
        anomaly_count += int(sources.get("surveillance_data", 0) // 2)

        raw_score = (
            WEATHER_WEIGHT * weather_severity
            + TERRAIN_WEIGHT * terrain_difficulty
            + (anomaly_count * ANOMALY_WEIGHT)
        )
        threat_score = max(0.0, min(100.0, round(raw_score, 2)))

        if threat_score >= 85:
            risk = RiskLevel.critical
        elif threat_score >= 65:
            risk = RiskLevel.high
        elif threat_score >= 35:
            risk = RiskLevel.medium
        else:
            risk = RiskLevel.low

        confidence = max(40.0, min(99.0, 55 + sources.get("sensor_reports", 0) * 5 + sources.get("historical_logs", 0) * 3))
        anomalies = [f"Detected anomaly signal #{idx + 1}" for idx in range(min(anomaly_count, 5))]

        assessment = ThreatAssessment(
            threat_score=threat_score,
            risk_level=risk,
            confidence=round(confidence, 2),
            priority_rank=1 if risk in {RiskLevel.critical, RiskLevel.high} else 2,
            primary_concern="Multiple anomalies detected" if anomaly_count >= 2 else "No significant anomaly cluster",
            anomalies=anomalies,
        )
        logger.info("Threat assessment complete score=%s risk=%s", assessment.threat_score, assessment.risk_level)
        return assessment
