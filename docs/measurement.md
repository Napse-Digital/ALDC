# Medição e aprendizado

## Medir resultado, não volume

Linhas de código, commits, PRs, tokens consumidos e quantidade de agentes não demonstram valor sozinhos. A unidade de avaliação é uma mudança que resolve um problema, passa pelos controles e permanece operável.

## Métricas de entrega e produto

Selecione métricas coerentes com o serviço:
- tempo entre demanda pronta e mudança disponível;
- taxa de falha de mudança;
- frequência de rollback;
- defeitos escapados para produção;
- tempo de recuperação;
- disponibilidade e latência, quando aplicável;
- resultado de negócio/usuário definido no work item.

Não use todas as métricas em todos os produtos. Cada uma precisa orientar uma decisão.

## Métricas do uso de IA

Avalie cada harness/modelo/workflow em tarefas representativas:
- taxa de critérios de aceitação satisfeitos;
- defeitos encontrados na revisão;
- defeitos que passaram pelos testes;
- retrabalho humano;
- tempo até uma mudança aprovada;
- custo computacional e custo financeiro;
- frequência de bloqueios por falta de contexto/permissão;
- incidentes e quase-incidentes de segurança.

Separe qualidade, custo e tempo. Um score único esconde trade-offs. Um modelo rápido e barato que exige horas de retrabalho pode ser mais caro no total.

## Benchmark interno

Quando comparar modelos ou agentes:
1. escolha tarefas reais, com tamanho e domínio representativos;
2. fixe o commit inicial, contexto, ferramentas e permissões;
3. defina testes e critérios antes da execução;
4. inclua casos de erro, regressão e segurança;
5. repita para reduzir efeitos de aleatoriedade;
6. preserve logs sem secrets e a versão das ferramentas;
7. reporte qualidade, custo, tempo e retrabalho separadamente;
8. não extrapole o resultado para domínios não testados.

Uma tarefa sintética isolada não representa coordenação, manutenção ou segurança em uma base de código viva.

## Limite para automação

Automatize uma etapa quando:
- ela ocorre com frequência;
- possui entradas e saídas identificáveis;
- a taxa de erro pode ser medida;
- a falha é detectável e recuperável;
- o custo de manutenção da automação é menor que o atrito removido.

Não automatize decisões ambíguas apenas para parecer que o processo é mais rápido.

## Revisão periódica

Quando a equipe acumular evidência suficiente, avalie:
- quais gates detectam defeitos reais;
- quais são ruído ou falsos positivos;
- quais etapas atrasam sem reduzir risco;
- quais skills e instruções são usadas;
- quais dependências de agente não pagam o custo;
- quais decisões de arquitetura precisam ser revisitadas.

Mude o processo com base em defeitos, retrabalho, custo e feedback operacional — não pela novidade de uma ferramenta.
