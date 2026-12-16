# Vídeo STAR - roteiro de aproximadamente 4min30s

Antes de gravar: terminar a validação Docker local, executar o pipeline, abrir MLflow e o notebook. Evitar gastar o vídeo instalando dependências ou esperando treino. Inserir o link real na entrega; não há link de vídeo gravado neste pacote.

## 0:00-0:35 - Situation

"Uma empresa de e-commerce quer identificar sessões com propensão de compra. Usamos o Online Shoppers Purchasing Intention, com 12.330 sessões e cerca de 15,47% de compras. O objetivo é demonstrar uma solução reprodutível de engenharia de ML."

## 0:35-1:00 - Task

"Precisávamos organizar o código, fixar dependências e integrar Docker, DVC e MLflow, além de avaliar um modelo clássico sem usar o teste na escolha."

Mostrar estrutura, pyproject.toml e poetry.lock. Explicar separação produção/desenvolvimento.

## 1:00-2:25 - Action

Mostrar dvc.yaml: preprocess, train, evaluate, plots e register. Mostrar o Dockerfile real e evidência de execução Docker depois que ela for obtida no computador do grupo.

"A divisão é estratificada, com seed 42. Comparamos regressão e floresta em cinco folds do treino. O pré-processamento fica dentro do pipeline, evitando aprender categorias e medianas com o teste. Selecionamos por ROC-AUC média."

Abrir MLflow: mostrar duas runs com parâmetros e métricas de CV. Abrir Models: nome, versão e alias champion. Mostrar que o notebook carrega pelo alias.

## 2:25-3:40 - Result

"A Random Forest teve ROC-AUC média de 0,9230 na validação cruzada. No teste reservado, a ROC-AUC foi 0,9113, precisão 77,55% e recall 49,74%. Identificamos 190 das 382 compras. A AUC alta não significa que todas as compras foram detectadas."

Mostrar métricas e matriz, em seguida os oito testes passando. Mostrar o resultado de dvc repro, o Registry e os artefatos. Resultados anteriores não devem aparecer misturados.

## 3:40-4:30 - Lições e encerramento

"O ganho principal foi tornar dados, ambiente e experimentos rastreáveis. O modelo completo inclui o tratamento das entradas. Para uso real, precisaríamos revisar a disponibilidade temporal das variáveis, avaliar outras coortes e definir os custos da decisão."

Mostrar repositório atualizado e dividir a fala entre os integrantes conforme as contribuições reais. Não afirmar Docker validado ou deploy realizado antes de executar esses passos.
