# Engineering Systems Library — SLDC + ALDC + Napse Governance

Biblioteca versionada de engenharia, arquitetura, segurança, prompts, skills e contratos para projetar, construir, avaliar e operar software e sistemas de agentes.

Este repositório é a **fonte de padrões e artefatos reutilizáveis**. Não é, por si só, um runtime de agentes, um policy engine ou uma plataforma de deploy. As definições aqui armazenadas precisam ser aplicadas e verificadas pelos sistemas que as consomem.

## 1. O que este repositório organiza

| Camada | Pergunta que responde | Conteúdo |
|---|---|---|
| SLDC | Como construir e manter software com qualidade? | Workflow, gates, arquitetura, testes, segurança, release e operação |
| ALDC | Como projetar, avaliar, liberar e governar agentes? | Ciclo de vida de agentes, manifests, evals, capacidades e runtime contracts |
| Napse Governance | Quais invariantes organizacionais e técnicos os sistemas Napse devem respeitar? | Contratos versionados, políticas, escopos e mecanismos de conformidade |
| Standards | Quais soluções arquiteturais e técnicas podem ser reutilizadas? | Design de sistemas, segurança, criptografia, dados, confiabilidade e agentes |
| Skills | Como executar um procedimento especializado de forma repetível? | Entradas, etapas, critérios, limites e formato de saída |
| Prompts | Como enquadrar uma tarefa ou papel de modelo? | Prompts versionados, testáveis e com limites explícitos |
| Templates | Como registrar artefatos de maneira consistente? | ADRs, work items, contratos, manifests, avaliações e releases |

## 2. SLDC não é ALDC

**SLDC — Software Lifecycle Development & Control**

Governa o software que implementa produtos, APIs, serviços, ferramentas, runtimes e integrações: intake, descoberta, arquitetura, contrato, implementação, qualidade, segurança, release e operação.

**ALDC — Agent Lifecycle Development & Control**

Governa o agente como unidade operacional: missão, identidade, autonomia, contexto, ferramentas, memória, prompts, skills, avaliação, release, observabilidade, suspensão e aposentadoria.

Os dois ciclos se conectam, mas não se substituem:
- O código do runtime ALDC passa pelo SLDC.
- A configuração, identidade, capacidade e comportamento de cada agente passam pelo ALDC.
- Contratos Napse definem limites que ambos devem respeitar quando aplicáveis.
- O runtime precisa aplicar autorização e validação fora do modelo; prompts não são controles de segurança.

Visão arquitetural: [docs/repository-architecture.md](docs/repository-architecture.md).

## 3. Começar a usar

### Para uma pessoa ou agente que vai trabalhar em um repositório

1. Leia [AGENTS.md](AGENTS.md): regras locais, limites e autoridade.
2. Leia [docs/workflow.md](docs/workflow.md): etapas, gates e evidências do SLDC.
3. Use [prompts/README.md](prompts/README.md) para selecionar o prompt de cada gate; o orquestrador SLDC está em [prompts/sldc/00-orchestrator.md](prompts/sldc/00-orchestrator.md).
4. Leia [docs/agent-security.md](docs/agent-security.md) se houver agente com terminal, filesystem, rede ou ferramentas.
5. Preencha [templates/project-profile.md](templates/project-profile.md) com stack, comandos e ambientes reais.
6. Registre a demanda com [templates/work-item.md](templates/work-item.md).
7. Consulte [skills/README.md](skills/README.md) e carregue somente as skills necessárias.
8. Para decisões difíceis de reverter, use [templates/adr.md](templates/adr.md).
9. Classifique risco e controles em [docs/security-lifecycle.md](docs/security-lifecycle.md).
10. Não marque um gate como aprovado sem evidência verificável.

### Para aplicar o kit a um produto existente

Use [docs/adoption-checklist.md](docs/adoption-checklist.md). O kit não presume linguagem, framework, provedor de IA, cloud, banco ou topologia.

### Para criar ou operar um agente

1. Leia [aldc/README.md](aldc/README.md).
2. Use [prompts/README.md](prompts/README.md) e o [orquestrador ALDC](prompts/aldc/00-orchestrator.md) para selecionar o prompt correspondente a A0–A8.
3. Crie um manifesto a partir de [templates/agent-manifest.yaml](templates/agent-manifest.yaml).
4. Defina identidade, missão, permissões, ferramentas e fontes de contexto.
5. Referencie prompts e skills versionados; não copie políticas normativas para dentro deles.
6. Defina avaliação com [templates/agent-evaluation.md](templates/agent-evaluation.md).
7. Só habilite ferramentas quando o runtime aplicar schema, autorização, quotas, auditoria e aprovação exigida.
8. Passe código e infraestrutura pelos gates do SLDC.

### Para propor um contrato Napse

1. Consulte [governance/napse/README.md](governance/napse/README.md).
2. Use [templates/governance-contract.md](templates/governance-contract.md).
3. Declare escopo, owner, autoridade de aprovação, invariantes, enforcement, evidências, exceções e compatibilidade.
4. Mantenha `draft` ou `proposed` até aprovação explícita.
5. Versione mudanças incompatíveis e descreva migração.

## 4. Quando chamar cada skill

O agente deve selecionar a skill pelo tipo de trabalho, não carregar todas por padrão.

### Skills de ciclo de engenharia

| Skill | Chame quando | Não chame apenas porque |
|---|---|---|
| [sldc-orchestrator](skills/sldc-orchestrator/SKILL.md) | A demanda precisa ser conduzida por várias etapas/gates do SLDC | A tarefa é uma pergunta pontual ou alteração trivial |
| [sldc-intake](skills/sldc-intake/SKILL.md) | Problema, escopo, usuário ou critérios de aceitação estão indefinidos | A demanda já está clara e limitada |
| [sldc-domain-architecture](skills/sldc-domain-architecture/SKILL.md) | Mudança afeta domínio, contratos, dados, módulos ou fronteiras | Mudança editorial ou local sem impacto estrutural |
| [sldc-test-first](skills/sldc-test-first/SKILL.md) | Novo comportamento, correção de bug ou regra de negócio | Documentação ou mudança sem comportamento testável |
| [sldc-grill-with-docs](skills/sldc-grill-with-docs/SKILL.md) | Explorar decisões de produto/domínio antes da spec | Requisito já está resolvido |
| [sldc-to-spec](skills/sldc-to-spec/SKILL.md) | Transformar decisões resolvidas em spec | Ainda existem decisões materiais abertas |
| [sldc-to-tickets](skills/sldc-to-tickets/SKILL.md) | Decompor spec em fatias verticais multi-sessão | Mudança cabe em uma sessão |
| [sldc-prototype](skills/sldc-prototype/SKILL.md) | Pergunta exige experimento executável/visual | Evidência documental já resolve |
| [sldc-diagnosing-bugs](skills/sldc-diagnosing-bugs/SKILL.md) | Bug difícil, intermitente ou regressão | Defeito óbvio com teste reproduzível |
| [sldc-implementation](skills/sldc-implementation/SKILL.md) | Plano e critérios estão definidos e há autorização para editar | Ainda falta decidir o que construir |
| [sldc-review-quality](skills/sldc-review-quality/SKILL.md) | Revisar diff, testes, legibilidade, regressões e qualidade | Ainda não existe implementação ou artefato para revisar |
| [sldc-security-review](skills/sldc-security-review/SKILL.md) | Mudança R2/R3, autenticação, autorização, dados sensíveis, integrações, rede, infra ou agentes | Mudança sem superfície relevante de segurança |
| [sldc-release-operations](skills/sldc-release-operations/SKILL.md) | Preparar release, deploy, rollout, observabilidade ou rollback | A tarefa termina em desenvolvimento local |
| [sldc-retro](skills/sldc-retro/SKILL.md) | Melhorar ambiente de engenharia após sessão | Retrospectiva de produto/negócio (use G8) |

### Skills especializadas

| Skill | Chame quando | Saída principal |
|---|---|---|
| [sldc-crypto-agility-pqc](skills/sldc-crypto-agility-pqc/SKILL.md) | Tokens, senhas, assinatura, criptografia, KMS, rotação, migração de algoritmos ou readiness PQC | Inventário criptográfico, portas/adaptadores e plano de migração |
| [sldc-design-system](skills/sldc-design-system/SKILL.md) | Criar ou evoluir tokens, componentes, estados e regras visuais | Design system versionado |
| [sldc-web-scraping](skills/sldc-web-scraping/SKILL.md) | Coletar dados de páginas/fontes autorizadas | Crawler, parser, schema e proveniência |
| [sldc-reverse-engineering](skills/sldc-reverse-engineering/SKILL.md) | Entender comportamento, estrutura ou contrato de sistema existente | Mapa de evidências, fluxos e hipóteses |
| [sldc-landing-page](skills/sldc-landing-page/SKILL.md) | Criar página focada em uma oferta/conversão | Brief, narrativa e landing page |
| [sldc-institutional-site](skills/sldc-institutional-site/SKILL.md) | Criar presença institucional multipágina | Sitemap, modelo editorial e site |
| [sldc-visual-system-extraction](skills/sldc-visual-system-extraction/SKILL.md) | Analisar referência visual autorizada e reconstruir implementação independente | Evidências, tokens, componentes e comparação |

A skill `sldc-visual-system-extraction` já coordena scraping, engenharia reversa e design system. Não carregue as skills componentes em duplicidade sem necessidade.

## 5. Como escolher entre skill, prompt, padrão e contrato

- **Skill:** procedimento com entradas, passos, validações, limites e saída. Use para tarefas repetíveis.
- **Prompt:** instrução de tarefa/papel para um modelo. Use quando o enquadramento textual é reutilizado e pode ser avaliado.
- **Standard:** padrão técnico com contexto, trade-offs e critérios de adoção. Use quando uma solução recorrente precisa ser documentada.
- **Governance contract:** regra normativa com escopo, autoridade, enforcement e evidência. Use quando sistemas precisam obedecer a uma invariável.
- **Template:** estrutura para criar artefatos consistentes.
- **Workflow:** sequência de estados e gates que organiza a execução.

Uma skill não pode substituir contrato; prompt não pode conceder permissão; padrão aprovado não é automaticamente obrigatório fora do escopo.

## 6. Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `AGENTS.md` | Instruções globais para agentes que trabalham neste repositório |
| `docs/` | Políticas do kit, workflow, segurança, arquitetura e operação |
| `skills/` | Procedimentos especializados |
| `prompts/` | Biblioteca de prompts versionados |
| `standards/` | Padrões técnicos e de design de sistemas |
| `governance/napse/` | Catálogo de contratos universais Napse |
| `aldc/` | Ciclo de vida e contratos de agentes |
| `templates/` | Modelos de ADR, contrato, prompt, manifest, avaliação e release |
| `.github/` | Templates e automações do repositório |

Consulte [docs/repository-architecture.md](docs/repository-architecture.md) para hierarquia de autoridade e regras de evolução.

## 7. Estado e autoridade dos artefatos

Todo padrão, prompt e contrato deve declarar um estado:
- `draft`: rascunho; não usar como norma.
- `proposed`: submetido a revisão.
- `approved`: aprovado somente no escopo declarado.
- `deprecated`: substituído, com caminho de migração.
- `retired`: fora de uso, preservado para histórico.

A presença de um arquivo no Git não significa aprovação Napse. Contratos universais precisam de owner e autoridade de aprovação definidos. Regras mais específicas podem fortalecer, mas não enfraquecer um contrato superior sem processo formal.

## 8. Princípios técnicos

- Comece pelo domínio e pelo problema real, não por uma tecnologia da moda.
- Use o menor desenho que exponha fronteiras, contratos e riscos.
- Selecione ferramentas por capacidade e evidência; nomes de ferramentas são exemplos, não requisitos universais.
- Segurança acompanha arquitetura, implementação, CI, supply chain, staging e runtime.
- Criptografia deve ser ágil, versionada, inventariada e preparada para migração; consulte [padrão crypto-agility/PQC](standards/cryptography/crypto-agility-pqc.md).
- Agentes são processos não confiáveis; o runtime, não o prompt, aplica permissões.
- Multiagente, RAG, MCP, event sourcing, microserviços e Kubernetes são escolhas condicionais.
- Não alegue automação, conformidade ou segurança sem evidência.

## 9. Estado atual

A biblioteca contém a baseline de SLDC, catálogo de skills, política de segurança R0–R3, primeira skill de crypto-agility, estrutura de padrões, biblioteca de prompts, catálogo inicial de governança Napse e arquitetura ALDC proposta.

Isso **não significa** que:
- todos os contratos Napse já foram aprovados;
- exista um runtime ALDC implementado;
- os prompts já tenham evals;
- os scanners e controles de CI estejam todos instalados;
- o sistema esteja certificado como PQC-ready.

A adoção é incremental: cada artefato ganha autoridade e automação somente quando houver owner, escopo, implementação e evidência.


## 8. Fluxo operacional de trabalho

A biblioteca agora distingue entrypoints de invocação explícita e procedimentos especialistas de invocação implícita. O fluxo comum é:

`sldc-grill-with-docs → sldc-to-spec → sldc-to-tickets → sldc-implementation → sldc-review-quality → sldc-retro`

Esse fluxo não é obrigatório em toda demanda. Uma mudança pequena pode ir direto à implementação; uma dúvida pode terminar após a investigação; release exige autorização específica. Veja o [catálogo de skills](skills/README.md) e o [roteador SLDC](skills/sldc-orchestrator/SKILL.md).

## 9. Maturidade e evolução da biblioteca

- [Comparação de maturidade com Matt Pocock](docs/assessment/2026-12-16-maturity-comparison.md)
- [Roadmap de melhoria](docs/assessment/improvement-roadmap.md)
- [Padrão de autoria de skills](docs/skill-authoring.md)
- [Glossário do domínio](GLOSSARY.md)

O repositório valida automaticamente metadados, catálogos e links de entrada via GitHub Actions. Essa validação garante integridade documental, não qualidade comportamental ou enforcement de runtime.
