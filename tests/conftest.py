"""Configure execução local antes da coleta dos testes."""
import os

os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
os.environ["MLFLOW_DISABLE_AGENT_HINT"] = "true"
os.environ["DVC_NO_ANALYTICS"] = "1"
