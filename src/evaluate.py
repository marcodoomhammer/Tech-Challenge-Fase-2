"""Avaliação final e associação dos resultados à run do campeão."""

import json

import joblib
import mlflow
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

from src.config import ROOT, TARGET, parameters, write_json
from src.tracking import configure_tracking


def calculate_metrics(y: object, score: np.ndarray, threshold: float = 0.5) -> dict[str, float]:
    """Calcule métricas binárias com limiar fixado antes da avaliação."""
    predicted = (score >= threshold).astype(int)
    return {
        "accuracy": float(accuracy_score(y, predicted)),
        "precision": float(precision_score(y, predicted, zero_division=0)),
        "recall": float(recall_score(y, predicted, zero_division=0)),
        "f1_score": float(f1_score(y, predicted, zero_division=0)),
        "roc_auc": float(roc_auc_score(y, score)),
        "average_precision": float(average_precision_score(y, score)),
    }


def predictions() -> tuple[pd.Series, np.ndarray]:
    """Carregue o pipeline gerado localmente e pontue o teste reservado."""
    model = joblib.load(ROOT / "models/model.joblib")
    test = pd.read_csv(ROOT / "data/processed/test.csv")
    return test[TARGET], model.predict_proba(test.drop(columns=TARGET))[:, 1]


def evaluate_model() -> None:
    """Registre o teste somente após a seleção do campeão em CV."""
    configure_tracking()
    y, score = predictions()
    threshold = parameters()["training"]["threshold"]
    metrics = calculate_metrics(y, score, threshold)
    matrix = confusion_matrix(y, score >= threshold, labels=[0, 1]).tolist()
    winner = json.loads((ROOT / "models/training.json").read_text())["winner"]
    write_json(ROOT / "metrics/scores.json", metrics)
    write_json(ROOT / "metrics/confusion_matrix.json", {"labels": [0, 1], "matrix": matrix})
    with mlflow.start_run(run_id=winner["run_id"]):
        mlflow.log_metrics({f"test_{key}": value for key, value in metrics.items()})
        mlflow.log_param("threshold", threshold)
        mlflow.log_artifact(str(ROOT / "metrics/scores.json"), "evaluation")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    evaluate_model()
