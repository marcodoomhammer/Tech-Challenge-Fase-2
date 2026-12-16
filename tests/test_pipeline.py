"""Dados e transformação: teste o comportamento, não somente a execução."""

import numpy as np
import pandas as pd
import pytest
from sklearn.linear_model import LogisticRegression

from src.config import TARGET
from src.data import load_raw_data
from src.evaluate import calculate_metrics
from src.pipeline import build_pipeline


def test_dataset_volume_and_binary_target() -> None:
    frame = load_raw_data()
    assert len(frame) == 12330
    assert set(frame[TARGET]) == {0, 1}
    assert frame[TARGET].sum() == 1908


def test_missing_columns_are_rejected(tmp_path) -> None:
    path = tmp_path / "invalid.csv"
    pd.DataFrame({"Month": ["May"]}).to_csv(path, index=False)
    with pytest.raises(ValueError, match="Revenue"):
        load_raw_data(path)


def test_pipeline_accepts_unknown_category_and_missing_number() -> None:
    frame = load_raw_data().iloc[:300]
    X, y = frame.drop(columns=TARGET), frame[TARGET]
    model = build_pipeline(LogisticRegression(max_iter=1500), list(X.columns)).fit(X, y)
    customer = X.iloc[:1].copy()
    customer["Month"] = "unknown"
    customer["PageValues"] = np.nan
    assert 0 <= model.predict_proba(customer)[0, 1] <= 1
    assert TARGET not in model.feature_names_in_


def test_imputation_uses_fit_data_only() -> None:
    X = pd.DataFrame({"PageValues": [1.0, 3.0, np.nan, 5.0], "Month": ["May"] * 4})
    model = build_pipeline(LogisticRegression(), list(X.columns)).fit(X, [0, 0, 1, 1])
    numeric = model.named_steps["preprocess"].named_transformers_["numeric"]
    assert numeric.named_steps["impute"].statistics_[0] == pytest.approx(3.0)
    model.predict(pd.DataFrame({"PageValues": [10000.0], "Month": ["May"]}))
    assert numeric.named_steps["impute"].statistics_[0] == pytest.approx(3.0)


def test_metrics_known_case() -> None:
    metrics = calculate_metrics([0, 0, 1, 1], np.array([0.1, 0.8, 0.2, 0.9]))
    assert metrics["accuracy"] == 0.5
    assert metrics["precision"] == metrics["recall"] == metrics["f1_score"] == 0.5
    assert metrics["roc_auc"] == pytest.approx(0.75)
