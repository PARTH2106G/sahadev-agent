"""Pydantic schemas for SAHADEV APIs."""

from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, field_validator


class RiskLevel(str, Enum):
    """Threat risk level."""

    low = "LOW"
    medium = "MEDIUM"
    high = "HIGH"
    critical = "CRITICAL"


class IntelligenceInput(BaseModel):
    """Payload for intelligence fusion."""

    mission_name: str = Field(..., min_length=2)
    sensor_reports: list[dict] = Field(default_factory=list)
    weather_data: dict = Field(default_factory=dict)
    terrain_data: dict = Field(default_factory=dict)
    historical_logs: list[dict] = Field(default_factory=list)
    surveillance_data: list[dict] = Field(default_factory=list)
    user_reports: list[dict] = Field(default_factory=list)


class ThreatAssessment(BaseModel):
    """Threat output structure."""

    threat_score: float = Field(..., ge=0, le=100)
    risk_level: RiskLevel
    confidence: float = Field(..., ge=0, le=100)
    priority_rank: int = Field(..., ge=1)
    primary_concern: str
    anomalies: list[str] = Field(default_factory=list)


class PredictionInput(BaseModel):
    """Payload for prediction generation."""

    mission_name: str = Field(..., min_length=2)
    threat_score: float = Field(..., ge=0, le=100)
    weather_severity: float = Field(default=0.0, ge=0, le=100)
    terrain_difficulty: float = Field(default=0.0, ge=0, le=100)
    resource_level: float = Field(default=100.0, ge=0, le=100)
    anomaly_count: int = Field(default=0, ge=0)


class PredictionOutput(BaseModel):
    """Prediction output data."""

    mission_success_probability: float = Field(..., ge=0, le=100)
    resource_sufficiency: float = Field(..., ge=0, le=100)
    route_risk: float = Field(..., ge=0, le=100)
    environmental_impact: float = Field(..., ge=0, le=100)
    failure_points: list[str]
    confidence: float = Field(..., ge=0, le=100)
    model_breakdown: dict[str, float]


class RecommendationOutput(BaseModel):
    """Recommendation output data."""

    primary_recommendation: str
    alternative_plans: list[str] = Field(default_factory=list)
    risk_mitigation: list[str] = Field(default_factory=list)
    resource_optimization: list[str] = Field(default_factory=list)


class ReflectionOutput(BaseModel):
    """Reflection result data."""

    prediction_quality: float = Field(..., ge=0, le=100)
    weak_evidence: list[str] = Field(default_factory=list)
    reassessment: str
    refined_recommendation: str


class HistoryItem(BaseModel):
    """History response item."""

    id: int
    category: str
    content: dict
    created_at: datetime

    model_config = {"from_attributes": True}


class DashboardResponse(BaseModel):
    """Dashboard aggregate response."""

    total_missions: int
    avg_threat_score: float
    high_risk_missions: int
    avg_prediction_confidence: float
    recent_recommendations: int


class MemoryCreate(BaseModel):
    """Generic memory create schema."""

    category: str
    content: dict
    notes: str = ""


class MissionCreate(BaseModel):
    """Mission create schema."""

    name: str
    threat_score: float = 0
    risk_level: RiskLevel = RiskLevel.low

    @field_validator("threat_score")
    @classmethod
    def ensure_score(cls, value: float) -> float:
        """Clamp threat score to accepted range."""

        return min(100.0, max(0.0, value))
