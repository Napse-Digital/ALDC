---
id: NAPSE-DATA-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "Aplicações, RAG, memória, ferramentas, logs, analytics e integrações"
effective_date: null
review_date: null
approval_record: null
---

# Classificação e tratamento de dados

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Estabelecer critérios mínimos para classificar, acessar, transferir, armazenar, reter e descartar dados tratados por sistemas Napse.

## Scope and exclusions

Aplica-se a dados de usuários, clientes, colaboradores, sistemas, agentes e operações. A classificação proposta é uma taxonomia organizacional inicial, não uma declaração de conformidade legal nem substituto de avaliação regulatória por produto.

## Normative requirements

1. Cada sistema MUST identificar owner, finalidade, origem, tenant e classificação dos conjuntos de dados relevantes antes de habilitar processamento persistente ou compartilhamento.
2. A classificação proposta contém: `public` (aprovado para divulgação), `internal` (não público de uso interno), `confidential` (informação de negócio ou pessoal com acesso restrito) e `restricted` (credenciais, segredos, fatores de autenticação e dados de impacto elevado). O owner de dados MUST validar a classificação aplicável antes da adoção.
3. Sistemas MUST coletar e disponibilizar apenas os dados necessários à finalidade declarada. Acesso por agente ou ferramenta MUST ser limitado ao tenant, usuário, finalidade e contexto autorizados.
4. Dados `confidential` e `restricted` MUST NOT ser enviados a modelo, fornecedor, ambiente ou região sem autorização explícita e avaliação dos fluxos de tratamento correspondentes.
5. Segredos, tokens e credenciais MUST NOT ser armazenados em prompts, memória conversacional, fixtures versionadas ou logs. Logs MUST minimizar payloads pessoais e sensíveis.
6. Cada conjunto persistente MUST declarar retenção, exclusão, backup, acesso e responsável. Dados não podem ser mantidos indefinidamente por ausência de prazo.
7. Exclusão ou correção MUST alcançar cópias operacionais, índices e embeddings dentro do prazo definido pelo owner; backups devem ter ciclo de expiração documentado.
8. Dados de tenants diferentes MUST permanecer isolados em armazenamento, consultas, retrieval, cache, logs e exportações.
9. Dados derivados, embeddings e agregados que ainda permitam inferir ou recuperar informação de origem MUST herdar controles compatíveis com a sensibilidade da fonte.

## Actors and trust boundaries

Atores: titular/usuário, owner de dados, controlador operacional, operador, agente, modelo/provedor, serviço de storage, pipeline de analytics e fornecedor externo. Fronteiras incluem coleta, persistência, transformação, retrieval, exportação, logging e descarte.

## Threats and failure modes

Exposição por contexto excessivo, leakage entre tenants, cópia para fornecedor não aprovado, retenção silenciosa em embeddings/backups, inferência a partir de dados derivados, logging de segredo e uso além da finalidade.

## Enforcement

- Aplicação: controle de acesso, isolamento de tenant, minimização e validação de finalidade.
- Infraestrutura: criptografia em trânsito/repouso e gestão de chaves apropriadas à classificação.
- Pipeline: redaction antes da observabilidade e filtros de dados para modelos/fornecedores.
- Operação: políticas de retenção/exclusão verificáveis, inventário e revisão de subprocessadores/fluxos externos.

## Evidence and conformance tests

- Inventário de dados com owner, finalidade, classificação, origem, tenant, destinos e retenção.
- Testes de isolamento, minimização, exportação e exclusão incluindo índices/embeddings.
- Evidência de configuração de storage, acesso e redaction.
- Registro das transferências externas autorizadas e avaliação aplicável.

## Exceptions

Exceção exige owner do dado, autoridade de privacidade/segurança designada, finalidade, conjunto de dados, destinatário, região, retenção, controles compensatórios e prazo. Dados `restricted` não podem ser transferidos a um modelo externo sem aprovação explícita e base operacional/legal validada pelo responsável competente.

## Compatibility and migration

Mudança de classificação, localização, formato, provedor, finalidade, retenção ou pipeline de transformação exige reavaliação do impacto e da compatibilidade. Migração preserva controles iguais ou mais fortes e inclui descarte comprovado do legado quando permitido.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
