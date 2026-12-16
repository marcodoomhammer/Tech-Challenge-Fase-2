"""Registro do campeão selecionado nesta execução e associação de evidências."""

import json

import mlflow

from src.config import ROOT, tracking_settings, write_json
from src.tracking import configure_tracking, registry_status


def register_model() -> None:
    """Crie uma versão e promova o alias champion sem usar teste na seleção."""
    client = configure_tracking()
    winner = json.loads((ROOT / "models/training.json").read_text())["winner"]
    _, _, name = tracking_settings()
    with mlflow.start_run(run_id=winner["run_id"]):
        mlflow.log_artifacts(str(ROOT / "reports/figures"), "figures")
        mlflow.log_artifact(str(ROOT / "params.yaml"), "configuration")
    version = mlflow.register_model(winner["model_uri"], name)
    client.set_registered_model_alias(name, "champion", version.version)
    client.set_model_version_tag(name, version.version, "selection", "training_cv_roc_auc")
    write_json(ROOT / "models/registry.json", registry_status())
    print(f"Registry: {name}, versão {version.version}, alias champion")


if __name__ == "__main__":
    register_model()
