"""Abra a UI local usando o mesmo SQLite do pipeline."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.config import tracking_settings  # noqa: E402

if __name__ == "__main__":
    uri, _, _ = tracking_settings()
    os.chdir(ROOT)
    subprocess.run(
        [
            sys.executable,
            "-m",
            "mlflow",
            "ui",
            "--backend-store-uri",
            uri,
            "--host",
            "127.0.0.1",
            "--port",
            "5000",
        ],
        check=True,
    )
