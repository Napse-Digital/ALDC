---
id: NAPSE-AGENT-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "Agentes, runtimes, ferramentas, serviços e owners de processo"
effective_date: null
review_date: null
approval_record: null
---

# Governança e ciclo de vida de agentes

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Definir requisitos mínimos para que cada agente Napse seja uma unidade operacional identificável, delimitada, avaliável, reversível e accountable.

## Scope and exclusions

Aplica-se a agentes interativos, assíncronos, always-on, delegados e multiagente em desenvolvimento, staging ou produção. Não exige um framework, grafo ou provedor específico.

## Normative requirements

1. Todo agente MUST ter `agent_id` estável, versão imutável, owner operacional, owner do processo, missão, usuários/beneficiários, não-objetivos e estado de ciclo de vida.
2. O agente MUST possuir manifesto versionado. O modelo base está em [templates/agent-manifest.yaml](../../templates/agent-manifest.yaml); projetos podem estendê-lo sem remover os campos de identidade, missão, política, capacidade, avaliação e operação.
3. Cada classe de ação MUST ser mapeada para autonomia explícita: observar, recomendar, redigir, executar ação reversível ou executar ação privilegiada/irreversível. Ausência de concessão implica que o agente não pode executar a ação.
4. A autonomia MUST ser aplicada por runtime e serviços, não por texto de prompt. Credenciais de produção e capacidades administrativas não são concedidas por padrão.
5. Agentes delegados MUST herdar escopos não superiores aos do chamador e preservar cadeia de identidade, objetivo, limites e auditoria.
6. Um agente MUST possuir mecanismo operacional de suspensão e revogação de capacidades, com owner e teste periódico compatível com o risco.
7. Versões liberadas MUST identificar modelo/provedor, prompts, skills, ferramentas, fontes de contexto, políticas e configuração que alteram comportamento.
8. Mudança material em qualquer componente comportamental MUST gerar nova versão ou release identificável e avaliação de impacto antes de ativação.
9. Um agente não pode ser ativado sem avaliação aplicável, aprovação explícita de release e plano de fallback/recuperação.
10. Aposentadoria MUST revogar credenciais, escopos, triggers, schedules e integrações; dados e evidências devem ser tratados sob políticas próprias.

## Actors and trust boundaries

Atores: sponsor do processo, owner do agente, operador do runtime, aprovador de risco, usuários, subagentes, ferramentas e serviços. Fronteiras de confiança incluem modelo, prompt, memória, retrieval, delegação, execução de ferramenta e efeitos externos.

## Threats and failure modes

Missão sem owner, autonomia não delimitada, escalação de privilégio por subagente, mudança silenciosa de modelo/prompt, agente órfão ativo, suspensão ineficaz e avaliação desconectada da versão liberada.

## Enforcement

- ALDC: manter manifesto e registro de ciclo por versão, com status de gates, evidências e aprovações.
- Runtime: validar identidade, autorização, quota, aprovação, estado e revogação fora do modelo.
- Operação: monitorar comportamento e testar suspensão; revogar triggers e credenciais na aposentadoria.
- Processo: nomear owners do agente/processo e autoridade de risco.

## Evidence and conformance tests

- Manifesto versionado e registro de ciclo com referências de evidência.
- Matriz de autonomia e permissões por ação.
- Evals normais, negativos, adversariais e regressivos vinculados à versão.
- Teste de suspensão, revogação e fallback.
- Registro da aprovação de ativação e de cada mudança material.

## Exceptions

Exceções de autonomia exigem autoridade de risco nomeada, ação/recurso exatos, justificativa, limites, controles compensatórios e validade. Não se pode dispensar identidade, autorização no serviço de efeito, ou mecanismo de suspensão para agente ativo.

## Compatibility and migration

O mesmo `agent_id` pode ter várias versões, mas releases publicados são imutáveis. Alterações de missão, modelo, prompt, skill, ferramenta, memória, retrieval, política ou runtime devem ser rastreadas; consumidores e dependências devem receber plano de migração ou rollback.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
