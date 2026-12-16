"""Contratos do pipeline e roundtrip real no Model Registry temporário."""

import ast
from pathlib import Path

import mlflow
import mlflow.sklearn
import pandas as pd
import yaml
from mlflow.models import infer_signature
from mlflow.tracking import MlflowClient
from sklearn.linear_model import LogisticRegression

from src.config import ROOT, tracking_settings


def test_training_does_not_read_test() -> None:
    tree = ast.parse((ROOT / "src/train.py").read_text())
    strings = [
        n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)
    ]
    assert not any("test.csv" in value for value in strings)
    stages = yaml.safe_load((ROOT / "dvc.yaml").read_text())["stages"]
    assert "data/processed/test.csv" not in stages["train"]["deps"]


def test_tracking_uri_override(tmp_path, monkeypatch) -> None:
    uri = "sqlite:///" + (tmp_path / "tracking.db").as_posix()
    monkeypatch.setenv("MLFLOW_TRACKING_URI", uri)
    assert tracking_settings()[0] == uri


def test_registry_roundtrip(tmp_path) -> None:
    previous = mlflow.get_tracking_uri()
    mlflow.set_tracking_uri("sqlite:///" + (tmp_path / "mlflow.db").as_posix())
    try:
        check_registry(tmp_path)
    finally:
        mlflow.set_tracking_uri(previous)


def check_registry(path: Path) -> None:
    """Registre e carregue pelo alias, sem substituir o MLflow por mocks."""
    client = MlflowClient()
    experiment = client.create_experiment("test", artifact_location=(path / "artifacts").as_uri())
    X = pd.DataFrame({"x": [0.0, 1.0, 2.0, 3.0]})
    model = LogisticRegression().fit(X, [0, 0, 1, 1])
    with mlflow.start_run(experiment_id=experiment):
        mlflow.log_metric("cv_roc_auc_mean", 0.75)
        info = mlflow.sklearn.log_model(
            model,
            name="test-model", serialization_format="cloudpickle",
            input_example=X.head(1),
            signature=infer_signature(X, model.predict(X)),
            pip_requirements=["scikit-learn==1.8.0"],
        )
        version = mlflow.register_model(info.model_uri, "test-model")
    client.set_registered_model_alias("test-model", "champion", version.version)
    loaded = mlflow.sklearn.load_model("models:/test-model@champion")
    assert loaded.predict(X).tolist() == model.predict(X).tolist()
