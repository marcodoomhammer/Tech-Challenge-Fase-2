"""Seleção por ROC-AUC em CV, sem ler o conjunto final de teste."""

import joblib
import mlflow
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate
from threadpoolctl import threadpool_limits

from src.config import ROOT, TARGET, parameters, write_json
from src.pipeline import candidates
from src.tracking import configure_tracking, log_candidate


def fit_candidate(name: str, model: object, X: pd.DataFrame, y: pd.Series) -> dict:
    """Avalie folds idênticos e ajuste o candidato nos dados completos de treino."""
    config = parameters()
    folds = StratifiedKFold(
        n_splits=config["training"]["cv_folds"],
        shuffle=True,
        random_state=config["data_split"]["random_state"],
    )
    with mlflow.start_run(run_name=name) as run, threadpool_limits(limits=1):
        scores = cross_validate(
            model,
            X,
            y,
            cv=folds,
            n_jobs=1,
            error_score="raise",
            scoring=["roc_auc", "f1", "precision", "recall"],
        )
        metrics = {
            f"cv_{key}_{stat}": float(getattr(scores[f"test_{key}"], stat)())
            for key in ["roc_auc", "f1", "precision", "recall"]
            for stat in ["mean", "std"]
        }
        model.fit(X, y)
        uri = log_candidate(model, X.head(3), metrics)
        mlflow.log_params({"cv_folds": folds.n_splits, "train_rows": len(X)})
    return {"name": name, "run_id": run.info.run_id, "model_uri": uri, **metrics}


def train_model() -> None:
    """Escolha o campeão desta execução pelo resultado médio em validação cruzada."""
    configure_tracking()
    frame = pd.read_csv(ROOT / "data/processed/train.csv")
    X, y = frame.drop(columns=TARGET), frame[TARGET]
    models = candidates(list(X.columns))
    rows = [fit_candidate(name, model, X, y) for name, model in models.items()]
    metric = parameters()["training"]["selection_metric"]
    winner = max(rows, key=lambda row: row[f"cv_{metric}_mean"])
    (ROOT / "models").mkdir(exist_ok=True)
    joblib.dump(models[winner["name"]], ROOT / "models/model.joblib")
    write_json(
        ROOT / "models/training.json",
        {
            "winner": winner,
            "candidates": rows,
            "selection": "Maior ROC-AUC média em 5 folds somente no treino",
        },
    )
    write_json(ROOT / "metrics/comparison.json", rows)
    print(f"Campeão por CV: {winner['name']}; ROC-AUC={winner['cv_roc_auc_mean']:.4f}")


if __name__ == "__main__":
    train_model()
