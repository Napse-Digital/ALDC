# Padrões de arquitetura e design de sistemas

Esta pasta contém padrões reutilizáveis e versionados. Um padrão é uma solução recorrente com contexto, forças, consequências e condições de aplicação — não uma regra para aplicar em todo produto.

## Organização

- `architecture/`: limites de domínio, módulos, serviços, dados e integração.
- `agent-systems/`: padrões para agentes, ferramentas, memória, orquestração e handoffs.
- `security/`: fronteiras, identidade, criptografia, isolamento e supply chain.
- `reliability/`: falhas, retries, idempotência, observabilidade e recuperação.
- `data/`: contratos, schemas, migração e proveniência.

## Como propor um padrão

Use `templates/system-design-pattern.md`. Um padrão precisa declarar:
1. problema e contexto;
2. forças e restrições;
3. estrutura/participantes;
4. fluxo ou sequência;
5. invariantes e contratos;
6. ameaças e modos de falha;
7. trade-offs e anti-patterns;
8. critérios de adoção e de não adoção;
9. exemplos e referências;
10. estado, versão, responsável e data de revisão.

## Estados

- `draft`: em elaboração, não é referência normativa.
- `proposed`: pronto para avaliação.
- `approved`: padrão aceito no escopo declarado.
- `deprecated`: substituído; mantém referência para migração.
- `retired`: não recomendado, preservado apenas para histórico.

Aprovação de um padrão não o torna universal: o escopo aprovado precisa estar explícito.
