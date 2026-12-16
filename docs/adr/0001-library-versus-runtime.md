# ADR-0001: Separar biblioteca de definições do runtime executável

- **Status:** superseded
- **Superseded by:** [ADR-0002](0002-integrated-aldc-product.md)
- **Date:** 2026-12-16
- **Decision owners:** repository maintainers
- **Scope:** Engineering Systems Library

## Context

O repositório reúne workflows SLDC/ALDC, skills, prompts, standards, templates e contratos Napse. Há risco de confundir definições documentadas com mecanismos que efetivamente executam ou impõem essas definições.

## Decision

Manter este repositório como fonte versionada de definições, procedimentos, padrões, contratos e evidências de referência. Implementações executáveis, adapters, policy enforcement e runtimes devem ser projetos/artefatos próprios que consomem versões explícitas desta biblioteca.

SLDC governa o ciclo de engenharia desses runtimes. ALDC governa o ciclo de vida de cada agente que eles hospedam. Um runtime não é considerado conforme apenas por apontar para este repositório.

## Consequences

- Prompts e skills não concedem permissões.
- Contratos só são normativos no escopo declarado e depois de aprovação explícita.
- Cada consumidor deve declarar quais versões de standards e contracts aplica.
- Evidência de enforcement deve vir do runtime, pipeline ou sistema executor.
- Mudanças na biblioteca não alteram automaticamente sistemas consumidores, salvo mecanismo de distribuição configurado.

## Alternatives considered

1. **Transformar a biblioteca no runtime:** rejeitado; mistura conteúdo normativo com estado, execução e permissões.
2. **Duplicar documentos em cada produto:** rejeitado; aumenta divergência e custo de manutenção.
3. **Biblioteca versionada + consumidores explícitos:** escolhido; mantém separação de responsabilidades e rastreabilidade.
