"""SAHADEV LangGraph sequential workflow."""

from __future__ import annotations

from typing import TypedDict

from app.agents.data_validator import DataValidatorAgent
from app.agents.intelligence_collector import IntelligenceCollectorAgent
from app.agents.prediction_agent import PredictionAgent
from app.agents.recommendation_agent import RecommendationAgent
from app.agents.reflection_agent import ReflectionAgent
from app.agents.threat_assessment import ThreatAssessmentAgent
from app.db.schemas import IntelligenceInput, PredictionInput

try:
    from langgraph.graph import END, START, StateGraph
except Exception:  # pragma: no cover
    END = "END"
    START = "START"
    StateGraph = None

DEFAULT_RESOURCE_LEVEL = 80.0


class WorkflowState(TypedDict, total=False):
    """Workflow state container."""

    intelligence_input: IntelligenceInput
    fused: dict
    validated: dict
    threat: dict
    prediction: dict
    recommendation: dict
    reflection: dict


class SAHADEVWorkflow:
    """Orchestrates sequential agents."""

    def __init__(self) -> None:
        self.collector = IntelligenceCollectorAgent()
        self.validator = DataValidatorAgent()
        self.threat_agent = ThreatAssessmentAgent()
        self.prediction_agent = PredictionAgent()
        self.recommendation_agent = RecommendationAgent()
        self.reflection_agent = ReflectionAgent()

    def run(self, intelligence_input: IntelligenceInput) -> dict:
        """Run workflow and return final report."""

        fused = self.collector.run(intelligence_input)
        validated = self.validator.run(fused)
        threat = self.threat_agent.run(validated)

        prediction_payload = PredictionInput(
            mission_name=intelligence_input.mission_name,
            threat_score=threat.threat_score,
            weather_severity=float(validated.get("weather_conditions", {}).get("severity", 20)),
            terrain_difficulty=float(validated.get("terrain_conditions", {}).get("difficulty", 20)),
            resource_level=DEFAULT_RESOURCE_LEVEL,
            anomaly_count=len(threat.anomalies),
        )
        prediction = self.prediction_agent.run(prediction_payload)
        recommendation = self.recommendation_agent.run(threat, prediction)
        reflection = self.reflection_agent.run(threat, prediction, recommendation)

        return {
            "fused_assessment": validated,
            "threat_assessment": threat.model_dump(),
            "prediction": prediction.model_dump(),
            "recommendation": recommendation.model_dump(),
            "reflection": reflection.model_dump(),
        }

    def compile_graph(self):
        """Create LangGraph workflow when dependency is available."""

        if StateGraph is None:
            return None

        graph = StateGraph(WorkflowState)

        graph.add_node("intelligence_collector", lambda state: {"fused": self.collector.run(state["intelligence_input"])})
        graph.add_node("data_validator", lambda state: {"validated": self.validator.run(state["fused"])})
        graph.add_node("threat_assessment", lambda state: {"threat": self.threat_agent.run(state["validated"]).model_dump()})

        def predict_node(state: WorkflowState) -> dict:
            threat = state["threat"]
            prediction_payload = PredictionInput(
                mission_name=state["intelligence_input"].mission_name,
                threat_score=threat["threat_score"],
                weather_severity=float(state["validated"].get("weather_conditions", {}).get("severity", 20)),
                terrain_difficulty=float(state["validated"].get("terrain_conditions", {}).get("difficulty", 20)),
                resource_level=DEFAULT_RESOURCE_LEVEL,
                anomaly_count=len(threat.get("anomalies", [])),
            )
            return {"prediction": self.prediction_agent.run(prediction_payload).model_dump()}

        graph.add_node("prediction", predict_node)

        def recommendation_node(state: WorkflowState) -> dict:
            from app.db.schemas import PredictionOutput, ThreatAssessment

            threat = ThreatAssessment(**state["threat"])
            prediction = PredictionOutput(**state["prediction"])
            return {"recommendation": self.recommendation_agent.run(threat, prediction).model_dump()}

        graph.add_node("recommendation", recommendation_node)

        def reflection_node(state: WorkflowState) -> dict:
            from app.db.schemas import PredictionOutput, RecommendationOutput, ThreatAssessment

            threat = ThreatAssessment(**state["threat"])
            prediction = PredictionOutput(**state["prediction"])
            recommendation = RecommendationOutput(**state["recommendation"])
            return {"reflection": self.reflection_agent.run(threat, prediction, recommendation).model_dump()}

        graph.add_node("reflection", reflection_node)

        graph.add_edge(START, "intelligence_collector")
        graph.add_edge("intelligence_collector", "data_validator")
        graph.add_edge("data_validator", "threat_assessment")
        graph.add_edge("threat_assessment", "prediction")
        graph.add_edge("prediction", "recommendation")
        graph.add_edge("recommendation", "reflection")
        graph.add_edge("reflection", END)

        return graph.compile()
