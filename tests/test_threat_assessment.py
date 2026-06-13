"""Threat service tests."""

from app.db.schemas import RiskLevel
from app.services.threat_service import ThreatService


def test_threat_assessment_returns_valid_range() -> None:
    service = ThreatService()
    result = service.assess(
        {
            "weather_conditions": {"severity": 70, "anomalies": 1},
            "terrain_conditions": {"difficulty": 60, "anomalies": 1},
            "sources": {"surveillance_data": 4, "sensor_reports": 3, "historical_logs": 2},
        }
    )

    assert 0 <= result.threat_score <= 100
    assert result.risk_level in {RiskLevel.low, RiskLevel.medium, RiskLevel.high, RiskLevel.critical}
    assert 0 <= result.confidence <= 100
