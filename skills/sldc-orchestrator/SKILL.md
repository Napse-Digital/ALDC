---
name: sldc-orchestrator
description: Conduz uma demanda pelo workflow do SLDC, escolhendo as skills especializadas e registrando os gates. Use quando a pessoa pedir para planejar, implementar, corrigir, revisar ou liberar uma mudança de software.
metadata:
  invocation: explicit
  version: 1.0.0
---

# SLDC Orchestrator

## Propósito

Conduzir uma demanda pelas etapas aplicáveis do SLDC e preservar a responsabilidade humana por decisões e publicação.

## Entradas

- Work item ou descrição da demanda.
- Repositório e branch/worktree autorizados.
- Perfil técnico do projeto.
- Nível de risco e modo (Entrega ou Aprendizagem).

## Seleção de skills

Além do fluxo geral, carregue skills especializadas conforme o artefato solicitado:

| Pedido/necessidade | Skill especializada |
|---|---|
| Criar, auditar ou evoluir tokens e componentes reutilizáveis | sldc-design-system |
| Coletar dados de páginas/fontes autorizadas | sldc-web-scraping |
| Entender comportamento de sistema existente | sldc-reverse-engineering |
| Criar página focada em uma oferta/conversão | sldc-landing-page |
| Criar presença institucional multipágina | sldc-institutional-site |
| Extrair padrões visuais de referência autorizada e reconstruir uma implementação independente | sldc-visual-system-extraction |

A skill de extração visual já compõe scraping, engenharia reversa e design system. Não carregue as quatro em duplicidade, a menos que uma etapa precise ser executada isoladamente ou tenha escopo próprio.

## Procedimento

1. Leia AGENTS.md, docs/workflow.md e o perfil técnico do projeto.
2. Verifique estado do repositório, branch e alterações pré-existentes.
3. Classifique a demanda e declare quais gates se aplicam.
4. Execute sldc-intake quando problema ou aceitação não estiverem claros.
5. Selecione a skill especializada pela tabela acima.
6. Execute sldc-domain-architecture quando a mudança alterar domínio, contratos, dados, fronteiras ou arquitetura.
7. Execute sldc-test-first para comportamento novo ou corrigido.
8. Solicite aprovação do plano quando risco, dados, contrato, dependência ou infraestrutura forem afetados.
9. Execute sldc-implementation em fatias pequenas no workspace permitido.
10. Execute sldc-review-quality e sldc-security-review conforme criticidade.
11. Apresente evidências e solicite decisão humana de aceitação.
12. Execute sldc-release-operations somente quando o escopo incluir preparação de release.
13. Atualize documentação, work item e handoff.

## Gates

Registre cada gate como:
- PASS: evidência suficiente;
- BLOCKED: falta informação, permissão ou ambiente;
- WAIVED: exceção aprovada por pessoa responsável, com justificativa;
- N/A: não aplicável, com motivo.

Não marque PASS porque outro agente disse que passou. Verifique logs, testes, diffs e saídas.

## Aprovações obrigatórias

Pare e peça aprovação específica antes de:
- ampliar escopo;
- alterar dependências estruturais, contratos ou arquitetura;
- modificar CI, permissões, secrets ou infraestrutura;
- executar comandos destrutivos, migrations ou alterações de dados;
- habilitar rede ou acesso externo não previsto;
- fazer merge, publicar artefatos ou deploy de produção.

Para scraping e reconstrução visual, confirme autorização e limites da fonte antes da coleta. Não contorne autenticação, paywall, CAPTCHA, DRM, controles anti-bot ou rate limits. Não use a skill para phishing, impersonação ou captura de credenciais.

## Saída

Produza um resumo com:
- demanda e modo;
- skills especializadas acionadas;
- gates e status;
- decisões e aprovações;
- arquivos alterados;
- comandos e resultados;
- achados de revisão e segurança;
- riscos residuais;
- handoff para a próxima etapa.

## Limites

Não invente requisitos, não delegue decisões ao modelo, não crie subagentes por padrão e não interprete uma skill como autorização de sistema.


## Aplicação de segurança por risco

Consulte `docs/security-lifecycle.md` para classificar a mudança em R0–R3 e selecionar controles proporcionais.

- Acione `sldc-security-review` na fase de desenho para mudanças R2/R3 ou quando houver nova fronteira de confiança, identidade, dado sensível, integração, execução dinâmica ou infraestrutura.
- Em R0/R1, faça avaliação breve e registre N/A para controles avançados não aplicáveis.
- Em R2/R3, não adie threat assessment, contratos, autorização e validação de entrada para depois da implementação.
- Na verificação, selecione scanners e testes pela stack e pelo artefato; não imponha ferramentas sem contexto.
- Antes de release, confirme evidências de supply chain, staging e runtime que correspondam ao perfil.
- Não declare segurança aprovada apenas porque um scanner terminou sem findings.


## Roteamento para crypto-agility e ALDC

| Pedido/necessidade | Artefato/skill |
|---|---|
| Criptografia, tokens, senhas, assinatura, KMS, rotação, PQC ou crypto debt | `sldc-crypto-agility-pqc` + `standards/cryptography/crypto-agility-pqc.md` |
| Criar ou revisar um agente como unidade operacional | `aldc/README.md`, `templates/agent-manifest.yaml` e `templates/agent-evaluation.md` |
| Criar prompt reutilizável | `prompts/README.md` + `templates/prompt.md` |
| Criar ou alterar contrato universal Napse | `governance/napse/README.md` + `templates/governance-contract.md`; exigir autoridade de aprovação |
| Propor padrão de design de sistema | `standards/system-design/README.md` + `templates/system-design-pattern.md` |

Não confunda o ciclo de software (SLDC) com o ciclo do agente (ALDC). Código/runtime continua sob SLDC; identidade, capacidades, prompts, avaliações e operação do agente também precisam dos controles ALDC.


## Prompts de estágio

O catálogo de prompts operacionais está em [prompts/README.md](../../prompts/README.md). Para uma demanda que cruza gates, use o [orquestrador SLDC](../../prompts/sldc/00-orchestrator.md); para uma etapa isolada, use o prompt G correspondente. Prompts não substituem as skills referenciadas neste procedimento e não concedem permissões.
