"""Pipeline acadêmico local, sem telemetria das ferramentas por padrão."""
import os

# Configurar antes de importar MLflow: .env é lido posteriormente pelo projeto.
os.environ.setdefault("MLFLOW_DISABLE_TELEMETRY", "true")
os.environ.setdefault("MLFLOW_DISABLE_AGENT_HINT", "true")
os.environ.setdefault("DVC_NO_ANALYTICS", "1")
