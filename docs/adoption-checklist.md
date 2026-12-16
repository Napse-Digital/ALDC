# Checklist de adoção do SLDC por repositório

Este checklist aplica o kit a um sistema específico. O objetivo é adaptar os controles ao contexto real — não copiar uma arquitetura genérica para todos os produtos.

## 1. Descobrir o estado atual

- [ ] Identificar o responsável de produto e o responsável técnico.
- [ ] Classificar o sistema: interno, produto, serviço crítico, experimento ou biblioteca.
- [ ] Definir modo predominante: Entrega ou Aprendizagem.
- [ ] Mapear usuários, processos, domínio e dados.
- [ ] Identificar dados pessoais, financeiros, credenciais e outros ativos sensíveis.
- [ ] Inspecionar stack, versões, dependências e licenças.
- [ ] Mapear ambientes, deploy, CI, backups, observabilidade e incidentes conhecidos.
- [ ] Identificar testes existentes e comandos que realmente funcionam.
- [ ] Registrar riscos e lacunas como pendências, não como fatos presumidos.

**Entregável:** `docs/project-profile.md` preenchido com evidências do repositório.

## 2. Definir a política local

- [ ] Adaptar `AGENTS.md` sem enfraquecer os limites de segurança do kit.
- [ ] Definir quais diretórios o agente pode ler e escrever.
- [ ] Definir se a rede fica desligada, com allowlist ou habilitada por exceção.
- [ ] Confirmar que o agente não recebe credenciais de produção nem acesso ao host.
- [ ] Definir como worktrees/branches isolam sessões concorrentes.
- [ ] Definir quais operações sempre exigem aprovação humana.
- [ ] Definir responsáveis por aceitar exceções de segurança e qualidade.

**Entregável:** política local, perfil do sandbox e matriz de permissões.

## 3. Tornar qualidade repetível

- [ ] Definir comandos canônicos de setup, lint, typecheck, teste e build.
- [ ] Separar testes unitários, integração, contrato e E2E de acordo com o risco.
- [ ] Estabelecer test-first para comportamento novo e correções.
- [ ] Configurar scanner de segredos.
- [ ] Configurar auditoria de dependências e análise estática aplicável.
- [ ] Configurar CI para reproduzir localmente os gates obrigatórios.
- [ ] Garantir que falhas de checks bloqueiem o merge, salvo exceção formal.
- [ ] Criar template de pull request alinhado à revisão humana.

**Entregável:** pipeline de PR verde em um commit identificado e comandos documentados.

## 4. Definir entrega e operação

- [ ] Identificar como artefatos são construídos e versionados.
- [ ] Identificar ambientes e diferenças de configuração.
- [ ] Definir processo de staging e smoke tests.
- [ ] Documentar migrações e compatibilidade.
- [ ] Confirmar backup independente e teste de restauração quando dados exigirem.
- [ ] Definir logs, métricas, alertas e retenção.
- [ ] Definir rollout, rollback ou forward-fix.
- [ ] Definir quem pode liberar produção.

**Entregável:** checklist de release e runbook específico do serviço.

## 5. Criar uma demanda-piloto

Escolha uma mudança de tamanho pequeno ou médio, representativa do trabalho comum e reversível.

- [ ] Registrar a demanda com `templates/work-item.md`.
- [ ] Passar pelos gates aplicáveis do workflow.
- [ ] Usar o agente somente no workspace isolado.
- [ ] Escrever testes antes da implementação.
- [ ] Revisar o diff e os resultados dos checks.
- [ ] Registrar tempo, retrabalho, custo, defeitos e bloqueios.
- [ ] Observar o resultado em staging ou em ambiente controlado.

**Entregável:** uma mudança aceita com evidência de ponta a ponta.

## 6. Ajustar sem overengineering

Após a demanda-piloto:
- [ ] Identificar gates que encontraram defeitos reais.
- [ ] Identificar fricção que não reduziu risco.
- [ ] Avaliar se uma skill realmente se repetiu e vale ser criada.
- [ ] Avaliar se uma ferramenta adicional resolve uma limitação observada.
- [ ] Separar necessidades universais das exigências específicas do produto.
- [ ] Registrar alterações de processo e o motivo.

Não implemente todos os recursos opcionais de uma vez. Memória externa, RAG, MCP, multiagentes, grafos, filas, dashboards e novos serviços só entram quando houver necessidade demonstrada.

## Critério de adoção

O SLDC foi adotado no repositório quando uma demanda real consegue percorrer o fluxo com:
- contexto e dono definidos;
- escopo e permissões limitados;
- critérios e testes verificáveis;
- validação automatizada;
- revisão humana;
- evidência de release/rollback quando aplicável;
- aprendizado registrado.

A existência de arquivos de política, isoladamente, não prova que os controles estão funcionando.


## 2A. Calibrar segurança por risco

- [ ] Classificar mudanças e sistema em R0–R3 usando `docs/security-lifecycle.md`.
- [ ] Identificar ativos, dados, atores e fronteiras de confiança.
- [ ] Definir validação de entrada, contratos e autorização por recurso/ação.
- [ ] Definir menor privilégio para pessoas, serviços, agentes e pipelines.
- [ ] Configurar secret scanning local e no CI.
- [ ] Selecionar SAST/SCA e scans de IaC/container compatíveis com a stack.
- [ ] Definir quando testes de contrato, fuzzing e DAST são exigidos.
- [ ] Definir estratégia de SBOM, proveniência e assinatura conforme distribuição.
- [ ] Definir secret manager, logs/redaction, rate limiting e monitoramento conforme runtime.
- [ ] Registrar controles não adotados, justificativa e gatilho para reavaliação.

**Entregável:** perfil de segurança do projeto com controles obrigatórios, condicionais, exceções e evidências.
