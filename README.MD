# Tech Challenge Fase 2 - Propensão de compra

Gilson Viana Corrêa e Marco Antônio de Souza.

Pipeline de classificação do dataset Online Shoppers Purchasing Intention (UCI), com 12.330 sessões e alvo `Revenue`. O foco é engenharia: Poetry, Docker, DVC e MLflow Tracking + Model Registry. Esta revisão corrige a versão recebida; não fabrica histórico de commits.

## Começar no Windows / VS Code

Pré-requisitos: Python 3.12 ou 3.13 de 64 bits, Git e Poetry 2.5.3. Docker Desktop com contêineres Linux é necessário apenas para a execução containerizada. Abra no VS Code a pasta que contém este README e o pyproject.toml.

Se não tem Poetry, instale-o com `py -3.13 -m pip install poetry==2.5.3` (ou `-3.12`, conforme seu Python). Abra outro terminal se o comando não for reconhecido. Não é necessário executar o VS Code como administrador.

No PowerShell:

```powershell
poetry config virtualenvs.in-project true --local
poetry env use python
poetry install
Copy-Item .env.example .env
poetry run python scripts/setup_dvc.py
poetry run dvc repro
poetry run pytest -v
poetry run ruff check src scripts tests
```

O comando `poetry env use python` exige que `python --version` seja 3.12 ou 3.13. Para escolher explicitamente: `poetry env use "C:\caminho\Python313\python.exe"`. A instalação deve terminar sem erros antes de abrir os notebooks.

O ZIP contém o CSV original para facilitar a primeira execução. `setup_dvc.py` inicializa Git somente se não existir `.git`, configura um remoto local em `../tech-challenge-fase2-dvc-store`, adiciona o CSV ao cache e o envia a esse remoto. Não cria commits. Esse remoto local serve para demonstração; a equipe deve escolher um armazenamento compartilhado para colaboração entre computadores.

O pipeline grava em `models/`, `metrics/`, `reports/` e `.runtime/`. O treino e o registro rodam em cada `dvc repro` para produzir novas runs e versões no MLflow; os demais estágios mantêm o controle de dependências do DVC. Alterações em `.env` não são versionadas: rode novamente para aplicar configurações.

## Depois de clonar do Git

O CSV e os modelos são controlados pelo DVC, não pelo Git. Faça `poetry install` e copie `.env.example` para `.env`. Se tiver acesso ao remoto configurado:

```powershell
poetry run dvc pull
poetry run dvc repro
```

Se o remoto local do colega não estiver acessível, recupere o dataset público e prepare seu próprio remoto:

```powershell
poetry run python scripts/download_data.py
poetry run python scripts/setup_dvc.py
poetry run dvc repro
```

O download verifica o MD5 esperado antes de salvar. Fonte: https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset . A redistribuição e os termos do dataset devem acompanhar a referência oficial. O script baixa o ZIP oficial por HTTPS. Após gerar saídas, `poetry run dvc push` envia também os artefatos ao remoto configurado. Preserve esse armazenamento fora do repositório.

## Ver MLflow e o modelo registrado

```powershell
poetry run python scripts/mlflow_ui.py
```

Abra http://127.0.0.1:5000 . Em **Experiments**, selecione `propensao-compra-fase2` e veja parâmetros, métricas de CV, métricas finais do campeão e artefatos. Em **Models**, selecione `propensao-compra`: confira versão e alias `champion`. Pare com Ctrl+C.

SQLite e artefatos ficam em `.runtime/`, fora do Git e fora do pacote de distribuição. 

## Notebooks

Instale as extensões Python e Jupyter da Microsoft no VS Code. Em **cada notebook**, use Selecionar Kernel e escolha o Python retornado por `poetry env info --executable`.

1. `notebooks/Tech_Challenge_F2.ipynb`: dados, protocolo, comparação e avaliação.
2. `notebooks/02_mlflow_registry.ipynb`: consulta runs e carrega o modelo real pelo alias.

Execute primeiro o pipeline, depois **Run All** nos notebooks. Para execução pelo terminal:

```powershell
poetry run python scripts/run_notebooks.py
```

Ambientes que bloqueiam sockets Jupyter podem usar `--in-process`. As saídas entregues foram geradas nessa modalidade. O notebook não instala bibliotecas automaticamente. Se faltar uma dependência, confira o kernel e execute `poetry install` no terminal.

## Docker

```powershell
docker compose build
docker compose run --rm pipeline
docker compose --profile ui up mlflow
```

Abra http://127.0.0.1:5000 para a UI do contêiner. Os modelos, métricas e relatórios são persistidos em volumes locais. O Dockerfile instala produção com Poetry, instala o pacote e configura DVC sem SCM dentro da imagem. O CSV incluído entra na imagem; depois de um clone, faça `dvc pull` ou o download antes do build.

O backend do Docker fica em `.runtime-docker/`; o backend nativo fica em `.runtime/`. Use a UI correspondente ao modo de execução. Artefatos têm caminhos absolutos no backend, por isso os bancos não devem ser misturados entre host e contêiner. Esta configuração é para demonstração local, com porta publicada apenas em 127.0.0.1. Deploy em nuvem é opcional e não foi feito.

**Limite da validação desta entrega:** Dockerfile e Compose foram preparados, mas não foi possível construir/rodar a imagem neste ambiente por ausência do motor Docker. Execute os três comandos acima no Windows antes da gravação. Detalhes em `docs/VALIDACAO.md`.

## Método e resultados da revisão

- Split estratificado 80/20, seed 42: 9.864 para treino, 2.466 para teste.
- Categorias e imputação aprendidas no pipeline, dentro de cada fold.
- Dois candidatos: Regressão Logística e Random Forest, mesmos cinco folds.
- Critério: maior ROC-AUC média de CV no treino. Teste avaliado somente após seleção.
- Limiar fixo 0,5. Sem busca de hiperparâmetros, calibração ou otimização pelo teste.
- Campeão: Random Forest. CV ROC-AUC = 0,9230; teste ROC-AUC = 0,9113.
- Teste: acurácia 89,98%, precisão 77,55%, recall 49,74%, F1 0,6061.
- Matriz: TN=2029, FP=55, FN=192, TP=190.

Ver `docs/MODEL_CARD.md`.

## Estrutura

```text
src/             configuração, dados, pipelines, treino, avaliação, figuras e Registry
scripts/         aquisição, remoto DVC, UI e execução de notebooks
tests/           oito verificações, incluindo roundtrip real no Registry
notebooks/       exploração e demonstração do MLflow
data/raw/        CSV original controlado pelo DVC
data/processed/  partições sem codificação aprendida
models/          pipeline completo, metadados de treino e registro
metrics/         comparação em CV e teste final
reports/         figuras e evidências de validação
docs/            Model Card, execução, checklist e roteiro STAR
```

