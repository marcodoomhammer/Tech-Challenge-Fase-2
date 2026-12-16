"""Preparação determinística e divisão estratificada; encoder fica no treino."""

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

from src.config import RAW, ROOT, TARGET, parameters


def load_raw_data(path: Path = RAW) -> pd.DataFrame:
    """Leia e valide o dataset sem aprender estatísticas de pré-processamento."""
    frame = pd.read_csv(path)
    required = {TARGET, "Weekend", "Month", "VisitorType"}
    if not required.issubset(frame.columns):
        raise ValueError(f"Colunas ausentes: {sorted(required - set(frame.columns))}")
    for column in [TARGET, "Weekend"]:
        if frame[column].isna().any() or not frame[column].isin([True, False, 0, 1]).all():
            raise ValueError(f"{column} deve conter somente booleanos ou 0/1")
        frame[column] = frame[column].astype(int)
    return frame


def preprocess_data() -> None:
    """Separe treino/teste antes de ajustar imputação ou codificação."""
    config = parameters()["data_split"]
    frame = load_raw_data()
    train, test = train_test_split(frame, stratify=frame[TARGET], **config)
    output = ROOT / "data/processed"
    output.mkdir(parents=True, exist_ok=True)
    train.to_csv(output / "train.csv", index=False)
    test.to_csv(output / "test.csv", index=False)
    print(f"Dados preparados: treino={len(train)}; teste={len(test)}")


if __name__ == "__main__":
    preprocess_data()
