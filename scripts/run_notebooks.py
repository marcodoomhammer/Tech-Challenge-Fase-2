"""Execute notebooks e salve saídas; --in-process atende ambientes sem sockets."""
import argparse
import os
import sys
from pathlib import Path

os.environ.setdefault("MLFLOW_DISABLE_TELEMETRY", "true")
os.environ.setdefault("MLFLOW_DISABLE_AGENT_HINT", "true")

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]


def in_process(notebook: object) -> None:
    """Execute células em ordem e interrompa no primeiro erro, sem kernel TCP."""
    from IPython.core.interactiveshell import InteractiveShell
    from IPython.utils.capture import capture_output
    InteractiveShell.clear_instance()
    shell = InteractiveShell.instance()
    for count, cell in enumerate([c for c in notebook.cells if c.cell_type == "code"], 1):
        with capture_output() as captured:
            result = shell.run_cell(cell.source, store_history=True)
        if result.error_in_exec or result.error_before_exec:
            raise RuntimeError(f"Erro na célula {count}") from (result.error_in_exec or result.error_before_exec)
        cell.execution_count = count
        cell.outputs = [nbformat.v4.new_output("stream", name=name, text=text)
                        for name, text in [("stdout", captured.stdout), ("stderr", captured.stderr)] if text]
        cell.outputs.extend(nbformat.v4.new_output("display_data", data=o.data, metadata=o.metadata)
                            for o in captured.outputs)
    InteractiveShell.clear_instance()


def main() -> None:
    """Use a mesma .venv do terminal; selecione esse kernel também no VS Code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--in-process", action="store_true")
    args = parser.parse_args()
    os.chdir(ROOT)
    for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        notebook = nbformat.read(path, as_version=4)
        if args.in_process:
            in_process(notebook)
        else:
            NotebookClient(notebook, timeout=180, kernel_name="python3").execute()
        notebook.metadata["execution"] = {"mode": "in-process" if args.in_process else "kernel",
                                          "python": sys.version.split()[0]}
        nbformat.validate(notebook)
        nbformat.write(notebook, path)
        print(f"Executado: {path.name}", flush=True)


if __name__ == "__main__":
    main()
