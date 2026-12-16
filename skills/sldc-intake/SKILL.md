---
name: sldc-intake
description: Transforma uma solicitação ambígua em um problema, resultado e critérios verificáveis. Use antes de planejar uma feature ou correção quando faltarem requisitos.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Intake

## Propósito

Descobrir qual problema precisa ser resolvido sem pular prematuramente para uma solução técnica.

## Entradas

- Solicitação, incidente ou oportunidade.
- Contexto de negócio e usuários afetados, se conhecido.
- Restrições existentes.

## Procedimento

1. Reescreva a solicitação como problema observado, sem propor implementação.
2. Identifique usuário/ator, contexto, frequência e impacto.
3. Separe fatos confirmados de hipóteses e lacunas.
4. Identifique resultado esperado e evidência de sucesso.
5. Liste o que está dentro e fora do escopo.
6. Identifique dados, permissões, integrações e obrigações relevantes.
7. Faça perguntas apenas sobre lacunas que possam mudar a decisão ou a aceitação. Pergunte uma por vez.
8. Preencha `templates/work-item.md`.

## Critérios de qualidade

- Cada critério de aceitação pode ser observado ou testado.
- O problema não está confundido com a solução sugerida.
- Não há requisito inventado para preencher lacunas.
- Risco, modo e responsável pela decisão estão registrados.

## Saída

Um work item com problema, resultado, escopo, critérios de aceitação, evidências e pendências.

## Limites

Não escolha stack, arquitetura ou fornecedor durante o intake, exceto quando isso for uma restrição já confirmada. Não transforme hipóteses em fatos.
