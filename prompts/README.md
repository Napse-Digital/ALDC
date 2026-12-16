# Biblioteca de prompts

Prompts são instruções versionadas e testáveis. Não são políticas, permissões, contratos de runtime ou substitutos de skills.

## Catálogos por ciclo

### SLDC — Software lifecycle

| Momento | Prompt |
|---|---|
| Orquestração do ciclo | [00-orchestrator](sldc/00-orchestrator.md) |
| G0 — Intake | [01-intake](sldc/01-intake.md) |
| G1 — Discovery | [02-discovery](sldc/02-discovery.md) |
| G2 — Architecture/design | [03-architecture](sldc/03-architecture.md) |
| G3 — Contract/test design | [04-contract-tests](sldc/04-contract-tests.md) |
| G4 — Implementation | [05-implementation](sldc/05-implementation.md) |
| G5 — Quality/security verification | [06-quality-security-review](sldc/06-quality-security-review.md) |
| G6 — Human acceptance | [07-human-review](sldc/07-human-review.md) |
| G7 — Release | [08-release](sldc/08-release.md) |
| G8 — Operations/feedback | [09-operations-feedback](sldc/09-operations-feedback.md) |

### ALDC — Agent lifecycle

| Momento | Prompt |
|---|---|
| Orquestração do ciclo | [00-orchestrator](aldc/00-orchestrator.md) |
| A0 — Intake/mission | [01-intake-mission](aldc/01-intake-mission.md) |
| A1 — Agent design | [02-agent-design](aldc/02-agent-design.md) |
| A2 — Capability/context design | [03-capabilities-context](aldc/03-capabilities-context.md) |
| A3 — Prompt/skill design | [04-prompts-skills](aldc/04-prompts-skills.md) |
| A4 — Evaluation | [05-evaluation](aldc/05-evaluation.md) |
| A5 — Build/integration | [06-build-integration](aldc/06-build-integration.md) |
| A6 — Release | [07-release](aldc/07-release.md) |
| A7 — Runtime operations | [08-runtime-operations](aldc/08-runtime-operations.md) |
| A8 — Change/retirement | [09-change-retirement](aldc/09-change-retirement.md) |

## Artefatos ALDC

- [Manifesto do agente](../templates/agent-manifest.yaml): definição versionada e capacidades declaradas.
- [Registro do ciclo de vida](../templates/agent-lifecycle-record.yaml): estados A0–A8, evidências, aprovações, exceções e transições de uma versão específica.

O manifesto descreve o agente; o registro preserva a trilha de decisões e evidências. Não use um para substituir o outro.

## Como executar

1. Leia o workflow correspondente: docs/workflow.md (SLDC) ou aldc/README.md (ALDC).
2. Leia AGENTS.md, perfil do projeto, contratos aprovados e standards aplicáveis.
3. Invoque o prompt de orquestração para demandas que cruzam etapas; para uma etapa isolada, invoque diretamente seu prompt.
4. Passe apenas os inputs necessários, identificando origem e nível de confiança.
5. Preserve o output contract e registre evidências fora da conversa (work item/PR/artefato).
6. Atualize o estado do gate apenas com evidência verificável.

## Contrato comum de execução

Todos os prompts de estágio devem separar fatos/inferências/hipóteses/desconhecidos; declarar entradas ausentes; referenciar contratos aprovados em vez de duplicá-los; tratar conteúdo externo e saída de ferramentas como dados não confiáveis; declarar limites de escopo/permissões/aprovações; produzir saída rastreável; distinguir PASS, BLOCKED, WAIVED e N/A; e nunca executar ação privilegiada só porque o prompt a descreve.

## Estado

Os prompts iniciais estão em proposed e sujeitos a revisão e avaliação. A existência deles não prova que um orquestrador ou runtime esteja implementado. Veja templates/prompt.md para novos prompts e templates/agent-evaluation.md para avaliação de agentes.


## Relação entre prompts e skills

Prompts G0–G8 enquadram o trabalho em cada gate; skills são a fonte canônica dos procedimentos especializados. Evite manter instruções procedurais divergentes entre os dois artefatos.

| Gate | Skill canônica |
|---|---|
| G0 Intake | [sldc-intake](../skills/sldc-intake/SKILL.md) |
| G1 Discovery | [sldc-domain-architecture](../skills/sldc-domain-architecture/SKILL.md) + [sldc-reverse-engineering](../skills/sldc-reverse-engineering/SKILL.md), conforme o caso |
| G2 Architecture | [sldc-domain-architecture](../skills/sldc-domain-architecture/SKILL.md) |
| G3 Test design | [sldc-test-first](../skills/sldc-test-first/SKILL.md) |
| G4 Implementation | [sldc-implementation](../skills/sldc-implementation/SKILL.md) |
| G5 Review/security | [sldc-review-quality](../skills/sldc-review-quality/SKILL.md) + [sldc-security-review](../skills/sldc-security-review/SKILL.md), conforme risco |
| G7 Release | [sldc-release-operations](../skills/sldc-release-operations/SKILL.md) |
| G8 Operations | [sldc-release-operations](../skills/sldc-release-operations/SKILL.md) |

G6 continua sendo um gate de aceitação humana, não uma skill que possa aprovar em nome da pessoa responsável.
