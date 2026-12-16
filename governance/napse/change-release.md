---
id: NAPSE-CHANGE-001
version: 0.1.0
status: proposed
owner: pending-designation
approver: pending-designation
scope: "Napse systems that explicitly adopt this contract"
consumers: "SLDC, ALDC, CI/CD, runtimes, agentes e operações"
effective_date: null
review_date: null
approval_record: null
---

# Mudança, release e aposentadoria

> **Status de autoridade:** proposta normativa. Os requisitos abaixo só se tornam obrigatórios após aprovação explícita e adoção no escopo declarado.

## Purpose

Manter releases identificáveis, mudanças comportamentais avaliadas, ativações autorizadas e aposentadorias sem permissões ou dependências órfãs.

## Scope and exclusions

Aplica-se a software, infraestrutura e agentes Napse. Para agentes, complementa o ciclo definido em [aldc/README.md](../../aldc/README.md); para código/runtime, aplica-se também o SLDC.

## Normative requirements

1. Todo release MUST apontar para um conjunto identificável de fontes, configurações e políticas. O artefato publicado MUST ser rastreável ao commit/build que o produziu.
2. Releases publicados MUST ser imutáveis. Correção ou mudança cria nova versão; não se altera retroativamente a versão que já está ativa.
3. Mudanças em código, infraestrutura, identidade, permissões, modelo/provedor, prompt, skill, ferramentas, memória, retrieval, policy ou limites que alterem comportamento MUST ser classificadas e avaliadas antes de ativação.
4. Mudança de agente MUST atualizar o manifesto e o registro de ciclo, apontar avaliação compatível e identificar consumidores/integrações impactados.
5. Ativação, publicação externa, deploy e aumento de autonomia MUST exigir autoridade explícita distinta da simples prontidão técnica.
6. Release MUST declarar ambiente, versão, escopo de rollout, owner, aprovações, evidências, riscos residuais e critérios de suspensão/rollback.
7. O mecanismo de suspensão/rollback MUST identificar a última versão conhecida como válida, efeitos pendentes, filas, credenciais e side effects que não podem ser revertidos automaticamente.
8. Incidentes e regressões MUST gerar avaliação de impacto e decisão rastreável sobre contenção, correção, rollback ou aceitação de risco.
9. Aposentadoria MUST revogar identidades, scopes, tokens, webhooks, schedules, triggers e integrações; dados e evidências seguem políticas de retenção e descarte.
10. A conclusão da aposentadoria MUST verificar dependências, credenciais e processos remanescentes, não apenas remover código ou prompt.

## Actors and trust boundaries

Atores: autor da mudança, reviewer, owner do serviço/agente, aprovador de release, runtime, operador, consumidor downstream e resposta a incidentes. Fronteiras incluem merge, build, assinatura/proveniência, promoção entre ambientes, ativação, suspensão e descarte.

## Threats and failure modes

Release adulterado, drift entre manifesto e runtime, ativação sem autorização, rollback incompleto, incompatibilidade de consumidor e credencial/triggers órfãos após aposentadoria.

## Enforcement

- SLDC: governar mudanças de código, CI, infraestrutura e distribuição.
- ALDC: governar versão, comportamento, capacidades, evals e estado do agente.
- Pipeline: gerar identificador/proveniência e impedir promoção sem checks requeridos.
- Runtime: ativar apenas versão/configuração aprovada; oferecer suspensão e revogação.
- Operação: manter rollback, incident runbook e verificação de aposentadoria.

## Evidence and conformance tests

- Release manifest vinculado a commit/build e versão do agente quando aplicável.
- Avaliações antes/depois da mudança com regressões e falhas críticas.
- Registro de aprovação de release e ativação.
- Teste de rollback/suspensão compatível com risco.
- Checklist e evidência de revogação/aposentadoria.

## Exceptions

Exceção exige owner do serviço/agente e autoridade de risco/release designada, justificativa, release exato, ambiente, escopo, janela, controles compensatórios e plano de reversão. Não se pode dispensar rastreabilidade de identidade, autorização ou capacidade de contenção para um agente ativo.

## Compatibility and migration

Mudanças incompatíveis exigem nova versão, análise de consumidores, janela de migração e plano de rollback. Descontinuação declara data, substituto quando houver, suporte residual e critérios de exclusão; evidências sujeitas a retenção não são apagadas por conveniência.

## Change log

- 0.1.0 — proposta inicial para revisão; ainda sem owner/approver designados.
