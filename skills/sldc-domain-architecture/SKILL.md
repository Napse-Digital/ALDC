---
name: sldc-domain-architecture
description: Analisa domínio, fronteiras, contratos e decisões técnicas proporcionais. Use antes de implementar mudanças arquiteturais, dados ou integrações.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Domain & Architecture

## Propósito

Produzir o esqueleto técnico da mudança antes de delegar implementação.

## Entradas

- Work item aprovado para descoberta.
- Código, testes e documentação do projeto.
- Perfil técnico e ADRs existentes.

## Procedimento

1. Inspecione a implementação atual antes de propor uma nova estrutura.
2. Mapeie atores, entidades, invariantes, estados, comandos, consultas e integrações afetadas.
3. Identifique propriedade de dados, limites de confiança e autorização.
4. Desenhe apenas as fronteiras necessárias para a mudança.
5. Avalie se a solução cabe nos módulos existentes.
6. Compare alternativas simples antes de propor serviço, fila, banco ou framework novo.
7. Avalie monólito/serviços e monorepo/multirepo como decisões separadas.
8. Defina contratos, erros, timeouts, retries e idempotência quando aplicável.
9. Registre um ADR se a decisão for transversal, cara de reverter ou de alto risco.
10. Atualize o plano no work item e aguarde decisão humana quando houver impacto relevante.

## Critérios de qualidade

- Cada componente tem responsabilidade clara.
- Dependências seguem direção compreensível.
- A solução não introduz complexidade sem benefício verificável.
- Migrações e compatibilidade estão consideradas.
- As alternativas descartadas têm motivo.

## Saída

Mapa de domínio, fronteiras e contratos, proposta de mudança proporcional e ADR quando necessário.

## Limites

Não implemente nesta etapa. Não prescreva Clean Architecture, microserviços ou event sourcing automaticamente. Não decida por preferência estética.
