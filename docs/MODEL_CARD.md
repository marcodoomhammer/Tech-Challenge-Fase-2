# Model Card - Propensão de compra

## Uso e dados

Projeto acadêmico, versão 0.2.0. Integrantes: Gilson Viana Corrêa e Marco Antônio de Souza. Dataset UCI Online Shoppers Purchasing Intention: 12.330 sessões, 18 colunas incluindo Revenue, 1.908 compras (15,47%). MD5 do CSV: cc6ec1db03b4f10f8de52c56ff48b085.

Objetivo: classificar compra observada na sessão e estudar priorização. Não representa efeito causal de publicidade, receita preservada ou garantia de compra futura. Não há validação prospectiva brasileira ou por usuário.

## Protocolo

Split estratificado, seed 42, 9.864 treino / 2.466 teste. Cinco folds estratificados no treino. Categoria, imputação e escala ajustadas dentro de cada fold. Regressão Logística e Random Forest; maior ROC-AUC média seleciona o campeão desta execução. Não houve busca exaustiva ou comparação repetida no teste. Limiar 0,5 fixado.

| Candidato | ROC-AUC média CV | Desvio entre folds | F1 médio CV |
|---|---:|---:|---:|
| Regressão Logística | 0,9044 | 0,0065 | 0,6169 |
| Random Forest | 0,9230 | 0,0046 | 0,6116 |

Desvios não são intervalos de confiança. A escolha considera ROC-AUC e não F1. A floresta não foi escolhida por ganhar todas as métricas.

## Teste reservado do campeão

| Métrica | Resultado |
|---|---:|
| ROC-AUC | 0,9113 |
| Average Precision | 0,7189 |
| Acurácia | 0,8998 |
| Precisão | 0,7755 |
| Recall | 0,4974 |
| F1 | 0,6061 |

Matriz TN=2029, FP=55, FN=192, TP=190. Das 382 compras, 190 foram identificadas. O recall é limitado apesar da AUC alta. Score sem calibração adicional.

## Limitações

- Dados históricos e snapshot de sessões não garantem representatividade atual.
- Existem linhas repetidas. Não há identificador temporal/grupal confiável: split aleatório não prova independência por usuário ou ausência de correlação entre sessões.
- PageValues e outras variáveis precisam de revisão de disponibilidade temporal. Para prever antes da compra, cada variável deve existir no instante da decisão, sem informação posterior.
- OneHotEncoder tolera categorias desconhecidas, mas isso não garante desempenho fora da distribuição.
- Ajustar limiar ou campanha exige custo de contato, capacidade e validação separada. Não otimizar o limiar repetidamente neste teste.
- O backend SQLite/arquivos, alias champion e UI local são uma demonstração acadêmica. Autenticação, concorrência, observabilidade e segurança de produção não estão implementadas.

## Artefatos e reprodução

Pipeline completo em models/model.joblib; runs dos candidatos no MLflow; métricas finais associadas à run do campeão; modelo registrado como propensao-compra e alias champion. O arquivo models/registry.json registra a versão da execução incluída. Nova execução gera novos IDs e versão local. Só carregar artefatos joblib/MLflow de origem confiável.

Comandos: poetry install; poetry run python scripts/setup_dvc.py; poetry run dvc repro; poetry run pytest -v. Atualizar esta ficha se dados, código, parâmetros ou ambiente mudarem. Resultados anteriores da apresentação não se aplicam à revisão.
