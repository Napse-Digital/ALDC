---
id: NAPSE-OBS-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "Runtimes, agentes, APIs, ferramentas, jobs e operações"
effective_date: null
review_date: null
approval_record: null
---

# Auditoria e observabilidade

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Permitir reconstruir ações relevantes, atribuir responsabilidade, detectar desvios e operar incidentes sem coletar payloads sensíveis desnecessários.

## Scope and exclusions

Aplica-se a eventos de autenticação/autorização, execução de agentes, chamadas de ferramenta, aprovações, mudanças de configuração, releases e incidentes. Não exige fornecedor de logs, tracing ou SIEM específico.

## Normative requirements

1. Ações relevantes e efeitos externos MUST gerar evento de auditoria atribuível ao principal e ao serviço que executou a operação.
2. Eventos de agente MUST identificar, quando aplicável, `agent_id`, versão, instância, modelo/provedor, prompt/skill, ferramenta/versão, policy set, tenant, ambiente e work item/correlation ID.
3. Eventos de autorização/aprovação MUST registrar ação, recurso, decisão, autoridade, validade e motivo/código; não registrar material secreto ou payload integral por padrão.
4. Eventos MUST possuir timestamp normalizado (UTC), identificador de correlação e resultado suficiente para distinguir sucesso, negação, falha e execução parcial.
5. Logs operacionais, métricas, traces e trilhas de auditoria MUST ter finalidades, acessos e retenções definidos separadamente quando seus riscos diferirem.
6. Redaction e minimização MUST ocorrer antes da ingestão no destino de observabilidade e ser testadas com fixtures que contenham valores sensíveis.
7. Acesso a logs e auditoria MUST ser autenticado, autorizado e auditável. Evidências críticas SHOULD ser protegidas contra alteração ou exclusão não autorizada.
8. Alertas MUST estar associados a owner, severidade, ação de resposta e runbook; métricas sem pergunta operacional definida não devem ser coletadas apenas por volume.
9. Falha de telemetria MUST ser detectável. Para operações de alto impacto, indisponibilidade de auditoria pode bloquear a operação conforme política do sistema.

## Actors and trust boundaries

Atores: workload, agente, usuário, operador, pipeline de logs, auditor, resposta a incidentes e fornecedores de observabilidade. Fronteiras incluem instrumentação, redaction, transporte, armazenamento, consulta, exportação e retenção.

## Threats and failure modes

Repúdio, falsificação ou perda de evento, alteração de log, vazamento por telemetria, excesso de acesso, correlação incorreta e ação privilegiada sem evidência.

## Enforcement

- Runtime: emitir eventos estruturados e consistentes no boundary de efeito.
- Pipeline: redigir/minimizar dados, sincronizar relógio, preservar correlação e proteger integridade.
- Operação: alertar falhas de ingestão, controlar acessos, testar runbooks e aplicar retenção.
- Processo: definir owner, severidade e resposta por evento/alerta material.

## Evidence and conformance tests

- Exemplos de eventos e schema versionado.
- Testes de redaction e ausência de segredos.
- Evidência de correlação entre requisição, decisão e efeito externo.
- Testes de acesso, retenção, integridade e indisponibilidade de auditoria.
- Exercício documentado de pelo menos um alerta/runbook aplicável.

## Exceptions

Exceção exige owner operacional e autoridade de segurança, dados afetados, finalidade, risco, controles compensatórios e prazo. A exceção não pode ocultar ações privilegiadas ou eliminar a atribuição de identidade e resultado.

## Compatibility and migration

Mudança de schema, taxonomia de eventos, redaction, destino ou retenção exige compatibilidade entre produtores/consumidores e plano de migração. Eventos já emitidos preservam interpretação histórica por versão de schema.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
