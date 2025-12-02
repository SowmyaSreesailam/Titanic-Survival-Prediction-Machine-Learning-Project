from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import joblib
import pandas as pd

_MODEL_ARTIFACT: Dict[str, Any] | None = None


def _load_artifact() -> Dict[str, Any]:
    """Load and cache the serialized model artifact."""
    global _MODEL_ARTIFACT
    if _MODEL_ARTIFACT is None:
        artifact_path = Path(__file__).resolve().parent / "titanic_model.pkl"
        _MODEL_ARTIFACT = joblib.load(artifact_path)
    return _MODEL_ARTIFACT


def _build_dataframe(form_data: Dict[str, Any]) -> pd.DataFrame:
    """Create a single-row DataFrame matching the training feature schema."""
    base = {
        "Pclass": int(form_data["pclass"]),
        "Sex": str(form_data["sex"]).lower(),
        "Age": float(form_data["age"]),
        "Fare": float(form_data["fare"]),
        "SibSp": int(form_data["sibsp"]),
        "Parch": int(form_data["parch"]),
    }
    df = pd.DataFrame([base])
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["Alone"] = (df["FamilySize"] == 1).astype(int)
    df["Fare"] = df["Fare"].replace(0, pd.NA)
    return df


def predict_survival(form_data: Dict[str, Any]) -> Dict[str, Any]:
    """Return survival prediction + probability for the provided passenger."""
    artifact = _load_artifact()
    pipeline = artifact["pipeline"]
    feature_order = artifact["features"]

    input_df = _build_dataframe(form_data)[feature_order]
    survived = bool(pipeline.predict(input_df)[0])
    probability = float(pipeline.predict_proba(input_df)[0][1]) * 100

    return {
        "survived": survived,
        "probability": probability,
        "features": feature_order,
        "vector": input_df.iloc[0].to_dict(),
    }
