"""Lightweight ML model wrappers used by prediction service."""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression

try:
    from xgboost import XGBRegressor
except Exception:  # pragma: no cover - fallback when xgboost unavailable
    XGBRegressor = None


@dataclass
class ModelArtifacts:
    """Holds trained model instances."""

    random_forest: RandomForestRegressor = field(default_factory=lambda: RandomForestRegressor(n_estimators=50, random_state=42))
    linear_ts: LinearRegression = field(default_factory=LinearRegression)
    xgboost: object | None = None


class MLModelManager:
    """Train and run mission prediction models."""

    def __init__(self) -> None:
        self.artifacts = ModelArtifacts(
            xgboost=XGBRegressor(
                n_estimators=40,
                max_depth=3,
                random_state=42,
                learning_rate=0.1,
                objective="reg:squarederror",
                eval_metric="rmse",
            )
            if XGBRegressor
            else None
        )
        self._trained = False

    def _training_data(self) -> tuple[np.ndarray, np.ndarray]:
        """Create deterministic synthetic training data."""

        samples = np.array(
            [
                [20, 20, 20, 80, 0],
                [45, 40, 35, 70, 1],
                [70, 60, 55, 50, 2],
                [85, 75, 70, 35, 4],
                [95, 85, 80, 20, 5],
                [35, 25, 20, 95, 0],
                [55, 50, 45, 65, 2],
            ],
            dtype=float,
        )
        labels = np.array([88, 72, 55, 34, 18, 91, 63], dtype=float)
        return samples, labels

    def train(self) -> None:
        """Train models with synthetic baseline data."""

        X, y = self._training_data()
        self.artifacts.random_forest.fit(X, y)
        self.artifacts.linear_ts.fit(X[:, :1], y)
        if self.artifacts.xgboost is not None:
            self.artifacts.xgboost.fit(X, y)
        self._trained = True

    def predict_success(self, features: list[float]) -> dict[str, float]:
        """Return model predictions for mission success."""

        if not self._trained:
            self.train()

        arr = np.array([features], dtype=float)
        rf_pred = float(self.artifacts.random_forest.predict(arr)[0])
        ts_pred = float(self.artifacts.linear_ts.predict(arr[:, :1])[0])
        xgb_pred = float(self.artifacts.xgboost.predict(arr)[0]) if self.artifacts.xgboost is not None else rf_pred

        combined = max(0.0, min(100.0, (rf_pred + ts_pred + xgb_pred) / 3))
        return {
            "combined": combined,
            "random_forest": max(0.0, min(100.0, rf_pred)),
            "time_series": max(0.0, min(100.0, ts_pred)),
            "xgboost": max(0.0, min(100.0, xgb_pred)),
        }
