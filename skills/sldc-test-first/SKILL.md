---
name: sldc-test-first
description: Converte critérios de aceitação em testes antes de implementar comportamento. Use para features, bugs e mudanças contratuais.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Test First

## Propósito

Criar uma rede de segurança verificável antes que o agente altere a implementação.

## Entradas

- Critérios de aceitação;
- arquitetura e contratos aprovados;
- runner e convenções de teste do projeto.

## Procedimento

1. Leia testes existentes e identifique convenções.
2. Converta cada critério em um ou mais cenários.
3. Inclua caminho normal, limites, falhas e autorização quando relevantes.
4. Escolha o menor nível de teste adequado: unitário, integração, contrato ou E2E.
5. Identifique dependências reais e o que precisa de mock, stub ou fake.
6. Escreva os testes sem alterar implementação.
7. Rode os testes e confirme que falham pelo motivo esperado.
8. Se o teste passa antes da implementação, investigue se o cenário exercita o comportamento correto.
9. Registre comandos, resultado e limitações no plano de teste.

## Critérios de qualidade

- Teste verifica comportamento, não detalhes privados da implementação.
- Assertions detectam falha real.
- Mocks não substituem a integração que precisa ser validada.
- Cenários de segurança cobrem autorização e acesso indevido quando aplicável.
- Não há weakening ou skip silencioso de teste.

## Saída

Plano de teste preenchido e testes que falham antes da implementação, quando TDD se aplica.

## Limites

Não escreva a feature ou correção. Não crie teste tautológico para satisfazer cobertura. Para alterações não comportamentais, explique por que não há teste de comportamento.
