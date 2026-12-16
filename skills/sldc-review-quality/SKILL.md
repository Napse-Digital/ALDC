---
name: sldc-review-quality
description: Faz revisão independente e baseada em evidência de um diff, verificando separadamente aderência à spec e aos standards. Use antes da aceitação ou merge.
metadata:
  invocation: implicit
  version: 1.1.0
---

# SLDC Review & Quality

## Propósito
Revisar uma mudança por dois eixos independentes. Uma implementação pode seguir os standards e entregar comportamento errado, ou cumprir a spec e degradar a arquitetura.

## Entradas
- Work item/spec e critérios de aceitação.
- Fixed point: commit, branch, tag ou merge-base.
- Diff completo e commits.
- Standards, ADRs, perfil técnico e resultados de CI/testes.

## Procedimento
1. Fixe o ponto de comparação e confirme que o diff não está vazio. Inclua arquivos não rastreados quando o ambiente permitir.
2. Localize a spec de origem. Se não existir, declare que a revisão de spec está indisponível; não invente requisitos.
3. Leia standards e ADRs relevantes antes de avaliar o diff.
4. Faça duas revisões independentes, idealmente em contextos/subagentes separados:
   - **Standards:** convenções do repositório, desenho de módulos/interfaces, complexidade, acoplamento, duplicação, nomes, erros, segurança e manutenção.
   - **Spec:** requisitos atendidos, ausentes/parciais, comportamento incorreto e scope creep. Cite o critério correspondente.
5. Se subagentes independentes não estiverem disponíveis, mantenha duas passagens separadas e não misture achados.
6. Verifique testes e checks realmente executados. Diferencie PASS, FAIL, SKIPPED, UNAVAILABLE e CLAIMED.
7. Para cada achado, registre severidade, arquivo/trecho, evidência, impacto, cenário e remediação mínima.
8. Não reranqueie os dois eixos em um único score. Um eixo não compensa falha no outro.
9. Não corrija o diff durante a revisão. Entregue achados ao implementador para preservar independência.

## Formato de saída

### Standards
Achados, evidências, lacunas e resultado do eixo.

### Spec
Critérios atendidos/ausentes, scope creep, evidências e resultado do eixo.

### Checks e limitações
Comandos e resultados observados; testes não executados; ambiente indisponível.

### Resumo
Quantidade de achados por eixo e pior achado em cada um, sem declarar um vencedor agregado.

## Critérios de qualidade
- Todo achado tem evidência e consequência.
- Preferência estilística não é bug.
- Standards documentados prevalecem sobre heurísticas genéricas.
- Não repita problemas que tooling já detecta.
- Não declare aprovado o que não foi verificado.

## Limites
Revisão é somente leitura. Não altere código, testes ou configuração durante a avaliação. Não aprove merge nem aceite risco em nome do responsável.
