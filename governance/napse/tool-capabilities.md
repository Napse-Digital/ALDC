---
id: NAPSE-TOOL-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "Tool adapters, MCP servers, APIs, runtimes e agentes"
effective_date: null
review_date: null
approval_record: null
---

# Capacidades e contratos de ferramentas

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Tratar cada ferramenta exposta a um agente como capacidade explicitamente concedida, com contrato técnico e autorização verificável.

## Scope and exclusions

Aplica-se a funções locais, APIs, MCP tools, jobs, conectores e qualquer operação invocável por agente ou runtime. Não escolhe protocolo ou framework de tools.

## Normative requirements

1. Cada ferramenta MUST ter identificador, versão, owner, finalidade, operações permitidas, schema de entrada/saída e classificação de efeitos colaterais.
2. A definição MUST separar leitura, consulta, criação, alteração, exclusão, publicação e administração quando seus riscos diferirem.
3. Argumentos MUST ser validados contra schema e invariantes de domínio no serviço que executa a operação; validação feita apenas pelo modelo ou pelo prompt é insuficiente.
4. Cada chamada MUST autenticar e autorizar o principal e o tenant no boundary de execução, verificando scopes e estado da capacidade.
5. Ferramentas com efeito de escrita MUST definir idempotência, timeout, retry, cancelamento e resultado parcial; operações destrutivas ou irreversíveis MUST possuir confirmação/approval quando exigido pela política.
6. A ferramenta MUST impor limites de tamanho, taxa, custo e recursos compatíveis com seu risco. Shell, filesystem, browser e rede devem ter escopo explícito e sandbox apropriado.
7. Resultado de ferramenta MUST ser tratado como dado não confiável. Ele não pode alterar política, identidade, permissões ou instruções superiores do agente.
8. Auditoria MUST registrar principal, agente/versão, ferramenta/versão, operação, recurso, decisão, resultado e correlação, minimizando payload sensível.
9. Falha de autorização, schema ou dependência MUST produzir erro controlado, sem executar parcialmente o efeito protegido.

## Actors and trust boundaries

Atores: agente chamador, runtime, tool adapter, serviço de destino, provedor externo, owner da ferramenta e aprovador humano. Fronteiras incluem tradução de schema, autenticação, autorização, rede, execução e retorno de dados.

## Threats and failure modes

Tool spoofing, argumento malicioso, injection por resultado, confused deputy, acesso cross-tenant, retry duplicado, efeito parcial, SSRF, shell escape e vazamento por payload/log.

## Enforcement

- Registry/manifest: publicar finalidade, owner, versão, schema, scopes, efeitos, quotas e estado (proposed/approved/disabled).
- Runtime: expor somente capacidades aprovadas para o agente e validar argumentos/limites antes da chamada.
- Serviço de destino: repetir autenticação/autorização no ponto de execução.
- Operação: registrar auditoria, testar idempotência, limites e revogação.

## Evidence and conformance tests

- Testes de schema válido/inválido e invariantes de domínio.
- Testes de autorização positiva/negativa e isolamento por tenant.
- Testes de duplicidade, timeout, retry, cancelamento e falha parcial.
- Evidência de que resposta de ferramenta é tratada como dado não confiável.
- Auditoria vinculada a chamada e identidade.

## Exceptions

Exceção exige owner da ferramenta, aprovador de risco, justificativa, operações específicas, escopo, validade e plano de contenção. Ferramenta sem owner, schema ou autorização no destino não pode ser habilitada por exceção.

## Compatibility and migration

Mudança incompatível de schema, semântica, side effects, scopes ou comportamento de erro exige nova versão e adaptação dos consumidores. Desativar uma versão deve incluir inventário de agentes consumidores e janela de migração; não alterar silenciosamente comportamento publicado.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
