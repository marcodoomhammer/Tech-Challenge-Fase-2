"""Figuras calculadas com as mesmas predições usadas na avaliação final."""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay, RocCurveDisplay

from src.config import ROOT, parameters
from src.evaluate import predictions


def generate_plots() -> None:
    """Salve matriz e ROC sem exigir interface gráfica no contêiner."""
    y, score = predictions()
    threshold = parameters()["training"]["threshold"]
    output = ROOT / "reports/figures"
    output.mkdir(parents=True, exist_ok=True)
    ConfusionMatrixDisplay.from_predictions(
        y, score >= threshold, labels=[0, 1], cmap="Blues", colorbar=False
    )
    plt.title("Matriz de confusão - teste reservado")
    plt.savefig(output / "confusion_matrix.png", bbox_inches="tight")
    plt.close()
    RocCurveDisplay.from_predictions(y, score)
    plt.title("Curva ROC - teste reservado")
    plt.savefig(output / "roc_curve.png", bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    generate_plots()
