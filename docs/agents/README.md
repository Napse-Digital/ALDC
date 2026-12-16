# Configuração do ambiente de agentes deste repositório

Este diretório registra decisões locais necessárias para que skills e fluxos operem de forma consistente.

## Estado atual

- **Domínio:** um contexto de engenharia, com glossário em `/GLOSSARY.md` e ADRs em `/docs/adr/`.
- **Issue tracker:** ainda não configurado para as skills. O repositório possui GitHub Issues, mas a escolha de usar Issues como tracker operacional e o vocabulário de triagem precisa ser confirmada pelo mantenedor.
- **Publicação:** nenhuma skill deve criar issues, labels, branches, PRs ou releases sem instrução explícita para essa ação.

## Configuração do domínio

Leia [domain.md](domain.md) antes de alterar o glossário ou registrar ADRs.

## Configuração do issue tracker

Leia [issue-tracker.md](issue-tracker.md). Enquanto o estado estiver `unconfigured`, skills de spec/tickets podem produzir drafts, mas não devem publicar no tracker.
