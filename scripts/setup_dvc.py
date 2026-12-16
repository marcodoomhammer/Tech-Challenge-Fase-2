"""Prepare um remoto local de demonstração; use armazenamento compartilhado em equipe."""

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(*args: str) -> None:
    """Execute comandos na raiz e interrompa se houver erro."""
    subprocess.run(list(args), cwd=ROOT, check=True)


def main() -> None:
    """Inicialize Git se necessário, escolha remoto e disponibilize o dataset."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remote", default="../tech-challenge-fase2-dvc-store")
    args = parser.parse_args()
    if not (ROOT / ".git").exists():
        run("git", "init")
    run("dvc", "config", "core.analytics", "false")
    run("dvc", "remote", "add", "--force", "-d", "local", args.remote)
    run("dvc", "add", "data/raw/online_shoppers_intention.csv")
    run("dvc", "push", "data/raw/online_shoppers_intention.csv.dvc")
    print("Dataset publicado no remoto local. Preserve essa pasta fora do repositório.")


if __name__ == "__main__":
    main()
