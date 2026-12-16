---
name: sldc-release-operations
description: Avalia se uma mudança está pronta para staging ou release e prepara checklist operacional. Use depois da revisão e dos gates de qualidade.
metadata:
  invocation: explicit
  version: 1.0.0
---

# SLDC Release & Operations

## Propósito

Garantir que o artefato possa ser implantado, observado e recuperado por um processo controlado.

## Entradas

- PR e commit aprovado;
- resultados do CI;
- release checklist;
- plano de migração e rollback;
- perfil de ambiente e observabilidade.

## Procedimento

1. Confirme commit, versão e artefato.
2. Verifique checks de CI no commit exato.
3. Confirme revisão humana e exceções aprovadas.
4. Revise migrações, compatibilidade e backup independente.
5. Confirme secrets e configuração por ambiente.
6. Revise estratégia de rollout, health checks, métricas e alertas.
7. Confirme rollback ou forward-fix.
8. Preencha `templates/release-checklist.md`.
9. Prepare staging e registre resultado de smoke tests.
10. Apresente a decisão de prontidão a uma pessoa responsável.

## Critérios de qualidade

- O artefato é rastreável ao commit.
- Não há dependência de segredo de produção no workspace do agente.
- Dados e migrações têm plano de proteção.
- Operação e recuperação são possíveis.
- Riscos residuais estão claros.

## Saída

Checklist de release com status: Pronto, Bloqueado ou Pronto com exceção aceita.

## Limites

Não publique pacote, não faça deploy nem altere produção. A liberação é executada por pessoa responsável ou pipeline com gate humano aprovado.
