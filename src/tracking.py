"""Tracking local: cada candidato tem sua própria run com parâmetros e modelo."""

import hashlib
from typing import Any

import mlflow
import mlflow.sklearn
import pandas as pd
from mlflow.models import infer_signature
from mlflow.tracking import MlflowClient
from sklearn.pipeline import Pipeline

from src.config import RAW, ROOT, tracking_settings


def configure_tracking() -> MlflowClient:
    """Use o mesmo backend SQLite no treino, na avaliação e no Registry."""
    uri, name, _ = tracking_settings()
    mlflow.set_tracking_uri(uri)
    client = MlflowClient()
    if client.get_experiment_by_name(name) is None:
        location = (ROOT / ".runtime/artifacts").resolve().as_uri()
        client.create_experiment(name, artifact_location=location)
    mlflow.set_experiment(name)
    return client


def log_candidate(model: Pipeline, sample: pd.DataFrame, scores: dict[str, float]) -> str:
    """Registre métricas de CV e o pipeline ajustado, com exemplo e assinatura."""
    estimator = model.named_steps["classifier"]
    params = {key: str(value) for key, value in estimator.get_params().items()}
    mlflow.log_params(params)
    mlflow.log_metrics(scores)
    mlflow.set_tag("dataset_sha256", hashlib.sha256(RAW.read_bytes()).hexdigest())
    mlflow.set_tag("selection_scope", "cv_on_training_only")
    signature = infer_signature(sample, model.predict(sample))
    info = mlflow.sklearn.log_model(
        model,
        name="pipeline", serialization_format="cloudpickle",
        signature=signature,
        input_example=sample,
        pip_requirements=["scikit-learn==1.8.0", "pandas==2.2.3"],
    )
    return info.model_uri


def registry_status() -> dict[str, Any]:
    """Consulte o alias champion e confira a run de origem."""
    client = configure_tracking()
    _, _, name = tracking_settings()
    version = client.get_model_version_by_alias(name, "champion")
    run = client.get_run(version.run_id)
    return {
        "name": name,
        "version": version.version,
        "run_id": version.run_id,
        "alias": "champion",
        "status": version.status,
        "metrics": run.data.metrics,
    }
