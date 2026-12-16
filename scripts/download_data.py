"""Recupere o dataset público e valide a integridade contra o arquivo original."""

import hashlib
import io
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = (
    "https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip"
)
EXPECTED_MD5 = "cc6ec1db03b4f10f8de52c56ff48b085"


def main() -> None:
    """Baixe da UCI e recuse conteúdo diferente do dataset analisado."""
    with urllib.request.urlopen(URL, timeout=60) as response:
        archive = zipfile.ZipFile(io.BytesIO(response.read()))
    member = next(
        name for name in archive.namelist() if name.endswith("online_shoppers_intention.csv")
    )
    data = archive.read(member)
    if hashlib.md5(data).hexdigest() != EXPECTED_MD5:
        raise ValueError("Checksum diferente: confira a fonte antes de mudar o arquivo .dvc")
    destination = ROOT / "data/raw/online_shoppers_intention.csv"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    print(f"Dataset conferido: {destination}")


if __name__ == "__main__":
    main()
