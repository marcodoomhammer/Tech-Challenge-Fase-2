"""Pipelines portáveis que incluem o tratamento de dados e o classificador."""

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.config import CATEGORICAL, parameters


def build_pipeline(estimator: object, columns: list[str]) -> Pipeline:
    """Aprenda categorias e estatísticas somente dentro do fit de cada fold."""
    categorical = [name for name in CATEGORICAL if name in columns]
    numeric = [name for name in columns if name not in categorical]
    numbers = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
    categories = Pipeline(
        [
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    preprocess = ColumnTransformer(
        [("numeric", numbers, numeric), ("categorical", categories, categorical)]
    )
    return Pipeline([("preprocess", preprocess), ("classifier", estimator)])


def candidates(columns: list[str]) -> dict[str, Pipeline]:
    """Compare um baseline linear e uma árvore ensemble com a mesma divisão."""
    config = parameters()
    seed = config["data_split"]["random_state"]
    forest = RandomForestClassifier(
        random_state=seed, n_jobs=1, **config["training"]["random_forest"]
    )
    linear = LogisticRegression(random_state=seed, **config["training"]["logistic_regression"])
    return {
        "logistic_regression": build_pipeline(linear, columns),
        "random_forest": build_pipeline(forest, columns),
    }
