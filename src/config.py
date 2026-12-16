"""Configuração compartilhada pelos estágios, notebooks e testes."""

import json
import os
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
TARGET = "Revenue"
RAW = ROOT / "data/raw/online_shoppers_intention.csv"
CATEGORICAL = [
    "Month",
    "VisitorType",
    "OperatingSystems",
    "Browser",
    "Region",
    "TrafficType",
    "Weekend",
]


def parameters() -> dict[str, Any]:
    """Leia parâmetros do pipeline versionados pelo DVC."""
    return yaml.safe_load((ROOT / "params.yaml").read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    """Persista um relatório legível, sem depender da pasta atual do terminal."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def tracking_settings() -> tuple[str, str, str]:
    """Carregue .env e use SQLite local para suportar o Model Registry."""
    load_dotenv(ROOT / ".env")
    (ROOT / ".runtime").mkdir(exist_ok=True)
    uri = os.getenv("MLFLOW_TRACKING_URI", "sqlite:///.runtime/mlflow.db")
    if uri.startswith("sqlite:///"):
        path = Path(uri.removeprefix("sqlite:///"))
        path = path if path.is_absolute() else ROOT / path
        path.parent.mkdir(parents=True, exist_ok=True)
        uri = "sqlite:///" + path.resolve().as_posix()
    experiment = os.getenv("MLFLOW_EXPERIMENT_NAME", "propensao-compra-fase2")
    name = os.getenv("MLFLOW_MODEL_NAME", "propensao-compra")
    return uri, experiment, name
