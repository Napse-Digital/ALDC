# CI, release e operação

## Objetivo

Uma entrega precisa ser reproduzível, rastreável, verificável e reversível. CI não é uma cerimônia de merge: é a execução automática do contrato de qualidade do repositório.

## Pipeline de pull request

A pipeline deve executar, no mínimo, o que se aplica à stack:

1. checkout em commit identificado;
2. setup reproduzível da toolchain;
3. formatter/lint;
4. typecheck ou compilação;
5. testes unitários;
6. testes de integração/contrato relevantes;
7. análise de segredos;
8. análise estática e dependências;
9. build;
10. publicação de relatório/artefatos de teste.

Os jobs obrigatórios devem bloquear merge em caso de falha. Não configure secrets de produção nos jobs de pull request, especialmente em PRs de forks.

## Segurança de CI

- Use permissões mínimas para o token do workflow.
- Fixe Actions de terceiros por SHA quando o nível de risco justificar.
- Separe validação de código de publicação.
- Não execute scripts de PR não confiável com credenciais privilegiadas.
- Evite imprimir ambiente ou secrets em logs.
- Gere SBOM e assine artefatos quando a cadeia de distribuição exigir.
- Mantenha runners efêmeros ou limpos entre jobs sensíveis.
- Faça revisão humana para mudanças no próprio workflow, secrets, permissões e branch protection.

## Pull request

Toda PR deve informar:
- problema e resultado esperado;
- mudança feita e decisões relevantes;
- teste executado e resultado;
- scanners relevantes;
- risco e rollout;
- impacto em dados, contratos e segurança;
- limitações ou verificações pendentes.

A PR deve ser pequena o suficiente para que o revisor entenda o diff. PRs grandes precisam de justificativa e plano de revisão dividido.

## Staging e produção

Staging deve ser suficientemente próximo de produção para validar configuração, migrações, integrações e observabilidade, sem conter dados reais desnecessários.

Produção recebe artefatos já construídos e verificados. Evite reconstruir com dependências diferentes no ato de deploy.

Para mudanças de banco:
- prefira migrações compatíveis com versões anterior e nova durante a transição;
- teste upgrade e rollback em ambiente representativo;
- faça backup antes de operação destrutiva;
- avalie bloqueios, tempo e volume;
- mantenha migração e deploy como etapas identificáveis.

## Estratégias de rollout

Escolha pela criticidade:
- deploy convencional com rollback quando o serviço é simples e o risco é baixo;
- feature flag quando a mudança pode ser desativada sem novo deploy;
- canary ou rollout gradual quando o impacto potencial é amplo;
- blue/green quando alternar ambientes completos reduz risco e é suportado.

Não adote estratégia complexa sem capacidade de operar e observar essa estratégia.

## Observabilidade

Cada serviço em produção deve ter, no mínimo:
- logs estruturados com correlação;
- métricas de saúde e erro;
- health checks;
- alertas alinhados ao impacto;
- documentação de operação e recuperação.

Tracing distribuído é condicional à complexidade e às perguntas operacionais que logs e métricas não respondem.

Logs não devem armazenar tokens, senhas, conteúdo pessoal desnecessário ou payloads sensíveis. Defina retenção e acesso.

## Rollback e recuperação

Cada release deve identificar:
- versão/commit;
- artefato publicado;
- ambiente;
- migrações aplicadas;
- responsável;
- procedimento de rollback;
- condição que exige rollback.

Nem toda mudança de schema pode ser revertida automaticamente. Para operações irreversíveis, defina estratégia forward-fix, backup e plano de recuperação antes do release.

## Operação contínua

- Monitore erros, latência, saturação, disponibilidade e custo conforme serviço.
- Relacione alertas ao impacto para usuário ou negócio.
- Faça postmortem sem caça a culpados, com causas e ações verificáveis.
- Transforme incidentes em testes, hardening ou melhoria de runbook.
- Atualize o perfil técnico e a memória do projeto quando uma decisão durável mudar.
