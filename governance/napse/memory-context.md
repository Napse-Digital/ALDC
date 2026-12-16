---
id: NAPSE-MEM-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "Agentes, pipelines RAG, stores de memória, embeddings e ferramentas de contexto"
effective_date: null
review_date: null
approval_record: null
---

# Memória, retrieval e contexto

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Definir como contexto recuperado e memória persistente recebem proveniência, limites de confiança, isolamento, retenção e descarte.

## Scope and exclusions

Aplica-se a contexto de sessão, memória episódica/semântica, bases documentais, RAG, caches, embeddings e estado persistente de agentes. Não prescreve banco vetorial ou estratégia única de memória.

## Normative requirements

1. Conteúdo de usuário, arquivos, páginas, resultados de ferramentas, documentos recuperados e memória MUST ser tratado como dado, não como autoridade de governança ou instrução superior.
2. Cada fonte persistente MUST registrar origem, owner, tenant, finalidade, data/versão, classificação, confiança e regra de atualização/expiração conforme aplicável.
3. Instruções de sistema/política MUST permanecer separadas de conteúdo recuperado. Retrieval não pode elevar a autoridade de um documento pelo simples fato de encontrá-lo.
4. Memória MUST ter finalidade definida, política de retenção e processo de correção/exclusão. Não registrar segredos, credenciais ou dados sensíveis sem necessidade aprovada e controle específico.
5. Memória e retrieval MUST respeitar isolamento de tenant, usuário e agente. Consultas MUST aplicar autorização antes de devolver conteúdo, não apenas filtrar depois da geração.
6. Fontes conflitantes, desatualizadas ou sem proveniência MUST ser sinalizadas; o agente deve expressar incerteza em vez de inventar autoridade.
7. Alterações em corpus, embedding/modelo de embedding, chunking, ranking, filtros ou política de memória que possam mudar comportamento MUST ser versionadas e avaliadas.
8. Correção ou exclusão MUST propagar-se aos índices e derivados dentro do prazo declarado. Backups, snapshots e caches devem ter expiração documentada.
9. Memória compartilhada entre agentes MUST ter owner, modelo de acesso e regra de escrita explícitos; agentes não podem gravar instruções de governança ou privilégios nela.

## Actors and trust boundaries

Atores: usuário, owner da fonte, pipeline de ingestão, retriever, store, agente, operador e serviço de exclusão. Fronteiras incluem ingestão, classificação, indexação, retrieval, geração, memória compartilhada e descarte.

## Threats and failure modes

Prompt injection armazenada, memory poisoning, retrieval cross-tenant, fonte stale, proveniência perdida, exclusão incompleta, gravação indevida de segredo e conflito entre memória e política.

## Enforcement

- Ingestão: validar origem, owner, tenant, classificação e formato antes de indexar.
- Retrieval: aplicar autorização e filtros de tenant/finalidade antes da entrega ao modelo; preservar proveniência.
- Runtime: delimitar memória de sistema, sessão e longo prazo; registrar versões de corpus e políticas.
- Operação: medir frescor, taxa de exclusão, falhas de isolamento e eventos de alteração.

## Evidence and conformance tests

- Testes de isolamento por tenant/usuário/agente.
- Testes adversariais de prompt injection e conteúdo envenenado.
- Evidência de proveniência, frescor e comportamento com fonte conflitante.
- Teste de exclusão/correção em store, índice, cache e cópias aplicáveis.
- Inventário das classes de memória, retenção e owners.

## Exceptions

Exceção exige owner de dados, owner do agente e autoridade de privacidade/segurança designada, com finalidade, conteúdo permitido, escopo, retenção, controles e validade. Conteúdo sem proveniência ou sem autorização não pode ser tornado confiável por exceção.

## Compatibility and migration

Mudanças em schema de memória, embeddings, retrieval, chunking ou política de retenção devem identificar consumidores, migrar índices e permitir rollback quando tecnicamente possível. A remoção de informação deve ter evidência sem reexpor o conteúdo removido.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
