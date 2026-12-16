---
name: sldc-review-quality
description: Faz revisão independente e baseada em evidência de um diff, testes e qualidade. Use antes de aceitar uma mudança.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Review & Quality

## Propósito

Encontrar defeitos, riscos e divergências do requisito antes do merge.

## Entradas

- Work item e critérios de aceitação;
- branch/diff;
- resultados de teste e CI;
- perfil técnico e ADRs relevantes.

## Procedimento

1. Leia critérios antes de inspecionar a implementação.
2. Revise o diff completo e contexto dos arquivos alterados.
3. Procure defeitos funcionais, regressões, condições de corrida e falhas de tratamento de erro.
4. Verifique autorização, validação de entrada, exposição de dados e segurança.
5. Confirme testes relevantes e identifique lacunas.
6. Verifique lint, tipos, build, scanner e CI.
7. Avalie manutenção, acoplamento e complexidade adicional.
8. Classifique achados por severidade e impacto.
9. Diferencie bug confirmado, risco provável e melhoria opcional.
10. Emita decisão: Aprovar, Solicitar mudanças ou Bloquear.

## Formato de achado

- Severidade:
- Local:
- Evidência:
- Impacto:
- Cenário de reprodução:
- Correção sugerida:

## Critérios de qualidade

- Cada achado tem evidência e consequência.
- Não confunda preferência estilística com defeito.
- Não declare aprovado o que não foi executado ou verificado.
- Uma revisão automatizada não substitui a revisão humana.

## Saída

Relatório de revisão com achados priorizados, checks observados e limitações.

## Limites

Por padrão, revisão é somente leitura. Não altere o código durante a revisão, para preservar independência entre implementação e avaliação.
