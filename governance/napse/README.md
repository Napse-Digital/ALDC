# Governança Napse — contratos universais

**Estado:** estrutura inicial. Nenhum contrato nesta pasta é automaticamente aprovado por existir no repositório.

## Objetivo

Armazenar invariantes que devem orientar produtos, serviços, agentes e operações Napse, mantendo clara a diferença entre:
- princípios universais da organização;
- contratos técnicos aplicáveis a múltiplos sistemas;
- políticas de produto/cliente;
- decisões ainda em proposta.

## Catálogo inicial de domínios

| Domínio | Contrato a formalizar | Consumidores |
|---|---|---|
| Identidade | Identidade de usuário, serviço, agente e workload | APIs, agentes, jobs, ferramentas |
| Autorização | Ação, recurso, tenant, escopo, delegação e revogação | Runtime, APIs, integrações |
| Dados | Classificação, minimização, retenção, proveniência e descarte | Aplicações, RAG, logs, analytics |
| Agentes | Identidade, missão, capacidade, ferramentas, limites e suspensão | ALDC runtime |
| Ferramentas | Schema, autorização, efeitos colaterais, idempotência e auditoria | Tool adapters/MCP |
| Memória e contexto | Origem, confiança, atualização, retenção e esquecimento | Agentes, retrieval |
| Segurança | Threat model, secrets, crypto-agility, supply chain e incidentes | Todos os sistemas |
| Observabilidade | Eventos, correlação, redaction, métricas e trilhas de auditoria | Runtime e operações |
| Mudança e release | Versionamento, compatibilidade, aprovação, rollback e incidentes | SLDC e ALDC |
| Interoperabilidade | APIs, eventos, schemas, versionamento e compatibilidade | Produtos e integrações |

## Forma de um contrato

Use `templates/governance-contract.md`. Todo contrato deve declarar:
- ID, nome, versão e estado;
- owner e autoridade de aprovação;
- objetivo e escopo;
- atores e sistemas consumidores;
- invariantes normativas (MUST/SHOULD/MAY);
- modelo de ameaça e riscos;
- enforcement: código, gateway, policy engine, CI, revisão ou processo;
- evidências e testes de conformidade;
- exceções, expiração e trilha de auditoria;
- compatibilidade, migração e changelog.

## Autoridade

- `draft` e `proposed` não são políticas obrigatórias.
- `approved` só vale no escopo publicado e após designação explícita de autoridade.
- Produto/cliente pode adicionar restrições mais fortes, nunca enfraquecer contrato superior sem processo formal.
- Prompts e skills não podem conceder permissões nem substituir enforcement em runtime.
