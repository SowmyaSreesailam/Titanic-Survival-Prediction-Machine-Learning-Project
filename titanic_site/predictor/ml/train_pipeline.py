from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

BASE_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = BASE_DIR / "titanic"
ARTIFACT_PATH = Path(__file__).resolve().parent / "titanic_model.pkl"
REPORT_PATH = Path(__file__).resolve().parent / "training_report.json"

FEATURES = [
    "Pclass",
    "Sex",
    "Age",
    "Fare",
    "SibSp",
    "Parch",
    "FamilySize",
    "Alone",
]
TARGET = "Survived"


def load_data() -> pd.DataFrame:
    train_path = DATA_DIR / "train.csv"
    df = pd.read_csv(train_path)
    if TARGET not in df.columns:
        raise ValueError(f"{TARGET} column missing in {train_path}")
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    dataset = df.copy()
    dataset["Sex"] = dataset["Sex"].str.lower()
    dataset["Fare"] = dataset["Fare"].replace(0, np.nan)
    dataset["FamilySize"] = dataset["SibSp"] + dataset["Parch"] + 1
    dataset["Alone"] = (dataset["FamilySize"] == 1).astype(int)
    return dataset


def build_pipeline() -> Pipeline:
    numeric_features = ["Age", "Fare", "SibSp", "Parch", "FamilySize"]
    categorical_features = ["Pclass", "Sex", "Alone"]

    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ]
    )

    model = LogisticRegression(max_iter=1000, solver="lbfgs")
    pipeline = Pipeline(steps=[("preprocess", preprocessor), ("model", model)])
    return pipeline


def train() -> Dict[str, float]:
    df = load_data()
    df = engineer_features(df)

    X = df[FEATURES]
    y = df[TARGET].astype(int)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    pipeline = build_pipeline()
    pipeline.fit(X_train, y_train)

    y_pred = pipeline.predict(X_test)
    y_prob = pipeline.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)

    artifact = {
        "pipeline": pipeline,
        "features": FEATURES,
    }
    joblib.dump(artifact, ARTIFACT_PATH)

    summary = {
        "accuracy": accuracy,
        "classification_report": report,
    }
    REPORT_PATH.write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    metrics = train()
    print(json.dumps(metrics, indent=2))

