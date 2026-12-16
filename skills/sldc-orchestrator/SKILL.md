---
name: sldc-orchestrator
description: Conduz uma demanda pelo workflow do SLDC, escolhendo as skills especializadas e registrando os gates. Use quando a pessoa pedir para planejar, implementar, corrigir, revisar ou liberar uma mudança de software.
---

# SLDC Orchestrator

## Propósito

Conduzir uma demanda pelas etapas aplicáveis do SLDC e preservar a responsabilidade humana por decisões e publicação.

## Entradas

- Work item ou descrição da demanda.
- Repositório e branch/worktree autorizados.
- Perfil técnico do projeto.
- Nível de risco e modo (Entrega ou Aprendizagem).

## Procedimento

1. Leia `AGENTS.md`, `docs/workflow.md` e o perfil técnico do projeto.
2. Verifique estado do repositório, branch e alterações pré-existentes.
3. Classifique a demanda e declare quais gates se aplicam.
4. Execute `sldc-intake` quando problema ou aceitação não estiverem claros.
5. Execute `sldc-domain-architecture` quando a mudança alterar domínio, contratos, dados, fronteiras ou arquitetura.
6. Execute `sldc-test-first` para comportamento novo ou corrigido.
7. Solicite aprovação do plano quando risco, dados, contrato, dependência ou infraestrutura forem afetados.
8. Execute `sldc-implementation` em fatias pequenas no workspace permitido.
9. Execute `sldc-review-quality` e `sldc-security-review` conforme criticidade.
10. Apresente evidências e solicite decisão humana de aceitação.
11. Execute `sldc-release-operations` somente quando o escopo incluir preparação de release.
12. Atualize documentação, work item e handoff.

## Gates

Registre cada gate como:
- `PASS`: evidência suficiente;
- `BLOCKED`: falta informação, permissão ou ambiente;
- `WAIVED`: exceção aprovada por pessoa responsável, com justificativa;
- `N/A`: não aplicável, com motivo.

Não marque `PASS` porque outro agente disse que passou. Verifique logs, testes, diffs e saídas.

## Aprovações obrigatórias

Pare e peça aprovação específica antes de:
- ampliar escopo;
- alterar dependências estruturais, contratos ou arquitetura;
- modificar CI, permissões, secrets ou infraestrutura;
- executar comandos destrutivos, migrations ou alterações de dados;
- habilitar rede ou acesso externo não previsto;
- fazer merge, publicar artefatos ou deploy de produção.

## Saída

Produza um resumo com:
- demanda e modo;
- gates e status;
- decisões e aprovações;
- arquivos alterados;
- comandos e resultados;
- achados de revisão e segurança;
- riscos residuais;
- handoff para a próxima etapa.

## Limites

Não invente requisitos, não delegue decisões ao modelo, não crie subagentes por padrão e não interprete a skill como autorização de sistema.
