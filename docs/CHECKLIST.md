# Conferência final

## Implementado e validado nesta revisão

- [x] Modelo clássico no dataset com 12.330 sessões.
- [x] Type hints, docstrings e responsabilidades separadas nos módulos principais.
- [x] Poetry com produção/dev separados; lock regenerado e instalação executada.
- [x] README com nome compatível em Linux.
- [x] .gitignore, .dockerignore e .env.example.
- [x] DVC com cinco estágios e lock atualizado por dvc repro.
- [x] Remoto DVC local: envio e recuperação do CSV em pasta vazia validados.
- [x] MLflow Tracking com parâmetros, métricas e modelos dos candidatos.
- [x] Registry real com versão e alias champion.
- [x] Oito testes pytest, incluindo roundtrip pelo Registry.
- [x] Dois notebooks executados em processo com saídas salvas.
- [x] Model Card e roteiro STAR atualizados.

## Preparado, pendente de execução no computador do grupo

- [ ] Construir a imagem com docker compose build.
- [ ] Executar docker compose run --rm pipeline sem erro.
- [ ] Abrir a UI com docker compose --profile ui up mlflow.
- [ ] Conferir execução Windows, kernel da .venv e abertura dos notebooks.
- [ ] Obter screenshots próprios de Docker e UI para o vídeo.

## Entrega humana

- [ ] Revisar o código e explicar as decisões na apresentação.
- [ ] Registrar contribuições reais em docs/CONTRIBUICOES.md.
- [ ] Publicar alterações e arquivos de configuração/lock no GitHub.
- [ ] Garantir acesso ao repositório e ao vídeo para avaliação.
- [ ] Gravar vídeo STAR de até cinco minutos e inserir link real.
- [ ] Validar as regras da instituição para declaração das ferramentas utilizadas.

Nenhum deploy em nuvem foi realizado. Ele é opcional no enunciado.
