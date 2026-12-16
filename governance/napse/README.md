# Governança Napse — catálogo de contratos

**Natureza:** conjunto de políticas e contratos da Napse. Não é parte automática do núcleo reutilizável do ALDC.

**Maturidade nesta revisão:** oito contratos concretos estão publicados como `proposed`. Eles definem requisitos verificáveis para revisão, mas **ainda não são políticas aprovadas nem possuem enforcement garantido**. Owner e autoridade de aprovação continuam pendentes de designação.

## Registro de contratos

| ID | Domínio | Contrato | Versão | Estado |
|---|---|---|---:|---|
| NAPSE-IAM-001 | Identidade | [Identidade de principal e workload](identity.md) | 0.1.0 | proposed |
| NAPSE-AUTHZ-001 | Autorização | [Autorização e delegação](authorization.md) | 0.1.0 | proposed |
| NAPSE-DATA-001 | Dados | [Classificação e tratamento de dados](data-handling.md) | 0.1.0 | proposed |
| NAPSE-AGENT-001 | Agentes | [Governança e ciclo de vida de agentes](agent-governance.md) | 0.1.0 | proposed |
| NAPSE-TOOL-001 | Ferramentas | [Capacidades e contratos de ferramentas](tool-capabilities.md) | 0.1.0 | proposed |
| NAPSE-MEM-001 | Memória e contexto | [Memória, retrieval e contexto](memory-context.md) | 0.1.0 | proposed |
| NAPSE-OBS-001 | Observabilidade | [Auditoria e observabilidade](observability-audit.md) | 0.1.0 | proposed |
| NAPSE-CHANGE-001 | Mudança e release | [Mudança, release e aposentadoria](change-release.md) | 0.1.0 | proposed |

Os domínios de **segurança transversal** e **interoperabilidade** continuam no catálogo de trabalho; são parcialmente cobertos por standards e políticas existentes, mas ainda não possuem contrato Napse próprio nesta pasta.

## Como interpretar o estado

- `draft`: material de trabalho, ainda não submetido à aprovação.
- `proposed`: proposta concreta aberta à revisão; não cria obrigação por si só.
- `approved`: norma aplicável somente dentro do escopo declarado, após owner, autoridade de aprovação, registro explícito e data efetiva estarem definidos.
- `deprecated` e `retired`: estados de substituição e encerramento, com histórico preservado.

Merge de PR, presença no Git, aprovação de código ou uso por um prompt **não equivalem automaticamente à aprovação de governança**. O campo `approval_record` deve apontar para a decisão explícita da autoridade competente. Nenhum contrato desta revisão está aprovado.

## Relação com ALDC e projetos consumidores

O ALDC define o processo reutilizável para especificar, avaliar, liberar e operar agentes. Este catálogo define propostas de política da Napse. Portanto:

1. Projetos Napse devem declarar explicitamente o conjunto de contratos aplicável àquele produto, ambiente e versão.
2. Projetos externos podem usar ALDC sem herdar os contratos Napse; devem declarar seu próprio perfil de governança ou registrar que ainda não há política externa selecionada.
3. Um contrato só pode ser tratado como requisito normativo quando estiver `approved` e dentro de seu escopo.
4. Contratos `draft` ou `proposed` podem orientar uma discussão ou ser adotados voluntariamente como restrições de projeto, mas precisam permanecer identificados como proposta.
5. Prompts, skills e manifests referenciam contratos; não duplicam nem substituem o enforcement.

## Forma e aprovação

Use [template de contrato](../../templates/governance-contract.md). Antes da aprovação, cada proposta precisa ter:
- owner responsável por manter o contrato;
- autoridade de aprovação e escopo de sua competência;
- revisão dos requisitos MUST/SHOULD, riscos e exceções;
- controles técnicos/processuais designados;
- testes ou evidências de conformidade;
- compatibilidade, migração e data de vigência.

A aprovação deve registrar contrato e versão exatos, escopo, decisão, autoridade, data e eventuais condições. Alteração incompatível exige nova versão e plano de migração.

## Relação com padrões existentes

Os documentos em `docs/agent-security.md`, `docs/security-lifecycle.md` e `standards/` continuam sendo referências técnicas do kit. Eles não se tornam automaticamente contratos Napse aprovados por serem referenciados aqui.
