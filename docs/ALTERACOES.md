# Alterações em relação ao ZIP recebido

- Removido o get_dummies aplicado ao dataset completo. Pipeline contém imputação, escala e OneHotEncoder, ajustados apenas no treino/fold.
- Comparação entre regressão e floresta por CV estratificada no treino. O teste saiu do estágio train.
- Log de parâmetros, métricas CV e modelos por run no MLflow; teste e figuras na run do campeão.
- Novo estágio register: Model Registry com alias champion e metadados verificáveis.
- Arquivos .env.example, .gitignore, .dockerignore, Dockerfile e compose.yaml.
- Dependências completas e poetry.lock atualizado; Python 3.12/3.13.
- Correção de README.MD para README.md, instruções de DVC/remoto/UI/Docker/notebooks.
- load_raw_data implementada e notebooks corrigidos e executados. Cópia divergente da raiz removida.
- Oito testes com pytest, type hints e docstrings, lint Ruff.
- Telemetria do MLflow desativada antes da importação, e DVC desativado nos comandos de validação.

As métricas mudaram pelo novo pré-processamento e protocolo. O objetivo da revisão não é maximizar a pontuação no teste. Nenhum commit ou publicação remota foi feito. O ZIP original permanece sem alterações; esta é uma cópia revisada.
