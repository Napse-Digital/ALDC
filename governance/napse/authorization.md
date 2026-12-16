---
id: NAPSE-AUTHZ-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "APIs, runtimes, ferramentas, serviços, jobs e agentes"
effective_date: null
review_date: null
approval_record: null
---

# Autorização e delegação

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Definir como uma identidade autenticada pode executar uma ação específica sobre um recurso em determinado tenant, ambiente e contexto.

## Scope and exclusions

Aplica-se a autorização de usuários, serviços, agentes e ferramentas, incluindo acesso a dados e efeitos externos. Não obriga RBAC, ABAC ou um produto de policy engine específico.

## Normative requirements

1. Sistemas MUST negar por padrão quando não houver decisão explícita de autorização.
2. Cada operação MUST ser autorizada no serviço ou boundary que efetivamente executa o efeito; autorização feita apenas no prompt, UI ou orquestrador não é suficiente.
3. A decisão MUST considerar, conforme aplicável, principal autenticado, ação, recurso, tenant, ambiente, escopo e contexto relevante. O cliente não pode definir unilateralmente atributos confiáveis.
4. Permissões MUST seguir menor privilégio e separar operações materialmente distintas, incluindo leitura, escrita, exclusão, publicação e administração.
5. Delegação MUST ser limitada em ação, recurso, tenant, ambiente e tempo; não pode exceder a autoridade do delegante. A cadeia de delegação deve ser verificável.
6. Operações privilegiadas, irreversíveis ou de impacto material MUST exigir aprovação humana externa ao modelo quando assim definido pela política do sistema.
7. A aprovação MUST ser vinculada à ação e aos parâmetros materiais exatos, ao principal, ao recurso, ao ambiente e à validade. Mudança material do payload invalida a aprovação anterior.
8. Revogação MUST impedir novas operações dentro de uma janela de propagação definida e testada. Cache de autorização não pode prolongar privilégio indefinidamente.
9. Falha ou indisponibilidade do mecanismo de autorização MUST falhar de forma segura para operações protegidas.

## Actors and trust boundaries

Atores: principal solicitante, serviço de autorização, serviço que aplica a decisão, delegante, aprovador humano e recurso protegido. A fronteira crítica é o ponto de execução do efeito, não a interface conversacional.

## Threats and failure modes

Confused deputy, privilege escalation, tenant crossover, approval replay, TOCTOU entre aprovação e execução, cache stale, confused identity, bypass de API e falha aberta por timeout.

## Enforcement

- Runtime: verificar a decisão para cada ação protegida e validar o resultado novamente no boundary de execução.
- Ferramentas: não aceitar autorização fornecida apenas pelo agente chamador; validar identidade e escopo no serviço destinatário.
- Aprovação: armazenar referência imutável da ação aprovada, identidade do aprovador, autoridade, data, validade e resultado.
- Operação: testar revogação, expiração e isolamento por tenant.

## Evidence and conformance tests

- Testes positivos e negativos por ação/recurso/tenant/ambiente.
- Testes de escalada, delegação, replay e alteração do payload após aprovação.
- Evidência de aplicação de autorização no serviço que realiza o efeito.
- Medição e teste da janela de propagação de revogação.

## Exceptions

Exceção exige autoridade de risco explicitamente designada, ação e recurso específicos, justificativa, controles compensatórios, limite temporal e auditoria. Não é permitido dispensar a validação no ponto de execução alegando que o modelo já verificou a permissão.

## Compatibility and migration

Mudanças em nomes de ações, recursos, scopes, roles, atributos de policy e semântica de delegação exigem análise de compatibilidade e testes de negação. Migrações não podem ampliar privilégios implicitamente.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
