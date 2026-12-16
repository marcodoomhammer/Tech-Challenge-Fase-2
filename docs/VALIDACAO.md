# Validação da revisão

Ambiente: Linux, Python 3.12.16. Dependências instaladas pelo Poetry 2.5.3 usando o poetry.lock incluído. DVC 3.67.1, MLflow 3.18.1 e Scikit-Learn 1.8.0. A validação é desta cópia revisada, não da pasta original no disco E:.

| Verificação | Resultado | Evidência |
|---|---|---|
| Poetry install | Concluído, incluindo o pacote | Instalação realizada a partir do lock |
| Poetry check | Concluído com avisos de depreciação da seção de metadados legada do Poetry | pyproject.toml e poetry.lock |
| Poetry build | sdist e wheel gerados | reports/validation/build.log |
| DVC repro --force | Cinco estágios concluídos | reports/validation/pipeline.log |
| DVC remoto local | Push do CSV e pull em diretório Git vazio concluídos; MD5 conferido | reports/validation/dvc_remote.log e dvc_restore.log |
| MLflow Tracking | Runs dos dois candidatos, parâmetros, métricas e pipelines | models/training.json e metrics/comparison.json |
| Model Registry | propensao-compra versão 1 READY, alias champion | models/registry.json |
| Pytest | 8 passed | reports/validation/tests.log |
| Ruff | All checks passed | reports/validation/lint.log |
| Notebooks | Dois executados em processo; sem erros de célula | reports/validation/notebooks.log e saídas nos notebooks |
| Docker/Compose | Configurações criadas e YAML conferido; build/run não executados | Dockerfile e compose.yaml |

## Limitações e avisos

- O ambiente não disponibiliza o motor Docker. Construção, execução e UI via Compose precisam ser verificadas no computador do grupo. Não apresentar esse item como validação concluída.
- Windows, seleção do kernel no VS Code e modo Jupyter com sockets não foram validados aqui. As células foram executadas em processo.
- O teste Registry roundtrip produziu um aviso de depreciação interno de SQLAlchemy/MLflow, sem falhas. Não foi ocultado nos logs.
- Durante uma primeira tentativa, a revisão automática bloqueou uma chamada de telemetria do MLflow. A configuração foi corrigida para MLFLOW_DISABLE_TELEMETRY=true antes da importação e os testes locais prosseguiram com essa variável. Não há necessidade de endpoint de telemetria para o pipeline acadêmico.
- Não foram realizados deploy em nuvem, publicação no GitHub ou gravação de vídeo.
- O pacote não distribui banco SQLite, cache DVC ou caminhos de artefatos locais. Reprodução gera novas runs na máquina de destino. O CSV e o modelo final estão incluídos para inspeção e início rápido.

## Fechar a validação no Windows

```powershell
poetry install
poetry run python scripts/setup_dvc.py
poetry run dvc repro
poetry run pytest -v
docker compose build
docker compose run --rm pipeline
docker compose --profile ui up mlflow
```

Após testar Docker, registre data, ambiente, saída dos comandos e screenshots próprios da UI. Atualize a apresentação e o checklist conforme os resultados. Não existe link de vídeo nesta versão porque a gravação depende dos integrantes.
