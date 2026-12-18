# ALDC — Agent Lifecycle Development & Control

Produto open source, integrado, modular e extensível para identificar, conduzir, controlar e verificar o ciclo de vida de software e agentes. O repositório reúne o Core do produto, workflows, contratos, adapters, documentação, prompts, skills e templates.

O ALDC é plug-and-play para projetos novos e existentes. Seu próprio orquestrador usa Deep Agents como harness e LangGraph como runtime; LangChain fornece abstrações e LangSmith é opcional. Essa stack não é imposta aos projetos gerenciados, que se integram por adapters.

## 1. O que o produto ALDC governa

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

Governa o ciclo de vida do agente e do software que o implementa: identidade, missão, composição comportamental, dependências, capacidades, avaliação, release, deploy, suspensão e aposentadoria. A identidade lógica não muda apenas porque modelo, provedor ou framework foram trocados; sua gestão é integrada ao NAF.

Os dois ciclos se conectam, mas não se substituem:
- O código do runtime ALDC passa pelo SLDC.
- A configuração, identidade, capacidade e comportamento de cada agente passam pelo ALDC.
- Contratos Napse definem limites que ambos devem respeitar quando aplicáveis.
- O runtime precisa aplicar autorização e validação fora do modelo; prompts não são controles de segurança.

Visão arquitetural: [docs/repository-architecture.md](docs/repository-architecture.md).
Modelo conceitual de domínio e Change: [docs/domain/change-data-model.md](docs/domain/change-data-model.md).
Decisões fundacionais: [ADR-0001](docs/adr/0001-library-versus-runtime.md) e [ADR-0002](docs/adr/0002-integrated-aldc-product.md).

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
4. Crie um [registro do ciclo de vida](templates/agent-lifecycle-record.yaml) para a versão, gates, evidências e aprovações.
5. Defina identidade, missão, permissões, ferramentas e fontes de contexto.
6. Referencie prompts e skills versionados; não copie políticas normativas para dentro deles.
7. Defina avaliação com [templates/agent-evaluation.md](templates/agent-evaluation.md).
8. Só habilite ferramentas quando o runtime aplicar schema, autorização, quotas, auditoria e aprovação exigida.
9. Passe código e infraestrutura pelos gates do SLDC.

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

A biblioteca contém a baseline de SLDC, catálogo de skills, política de segurança R0–R3, primeira skill de crypto-agility, estrutura de padrões, biblioteca de prompts, oito contratos Napse concretos em estado `proposed` e uma especificação ALDC A0–A8 com gates e transições, também `proposed`.

Isso **não significa** que:
- os contratos Napse propostos já foram aprovados ou possuem enforcement implementado;
- exista um runtime ALDC implementado ou que as transições documentadas sejam impostas automaticamente;
- os prompts já tenham evals;
- os scanners e controles de CI estejam todos instalados;
- o sistema esteja certificado como PQC-ready.

A adoção é incremental: cada artefato ganha autoridade e automação somente quando houver owner, escopo, implementação e evidência.


## 8. Fluxo operacional de trabalho

O SLDC combina **prompts de gate**, **skills de procedimento** e **gates de evidência**. O prompt mantém o enquadramento da etapa (objetivo, contexto, entradas, saída e critério de parada) e chama a skill correspondente para executar o procedimento especializado. Não mantenha uma segunda cópia do procedimento dentro do prompt.

### Visão do fluxo

```mermaid
flowchart TD
    A[Demanda / incidente / oportunidade] --> B[00-orchestrator: prompt + sldc-orchestrator]
    B --> C{Estado da demanda?}
    C -->|Problema ou escopo ambíguo| D[G0 Intake: 01-intake + sldc-intake]
    C -->|Decisões materiais em aberto| E[sldc-grill-with-docs]
    C -->|Bug difícil ou regressão| F[sldc-diagnosing-bugs]
    C -->|Pergunta exige experimento| G[sldc-prototype]
    C -->|Escopo definido| H[Entrar no gate aplicável]
    E --> I[sldc-to-spec após resolver decisões]
    I --> J{Multi-sessão ou dependências reais?}
    J -->|Sim| K[sldc-to-tickets]
    J -->|Não| L[Implementação direta]
    K --> L
    F --> M[G3: 04-contract-tests + sldc-test-first]
    G --> H
    D --> N[G1 Discovery: 02-discovery + skills de domínio / reverse engineering]
    H --> N
    N --> O[G2 Architecture: 03-architecture + sldc-domain-architecture]
    O --> P[G3 Contract & tests: 04-contract-tests + sldc-test-first]
    P --> Q[G4 Implementation: 05-implementation + sldc-implementation]
    L --> Q
    M --> Q
    Q --> R[G5 Verification: 06-quality-security-review + sldc-review-quality]
    R --> S[sldc-security-review quando o risco exigir]
    S --> T{Checks e evidências passaram?}
    T -->|Não| Q
    T -->|Sim| U[G6 Human acceptance: 07-human-review]
    U --> V{A pessoa responsável aprovou o diff exato?}
    V -->|Não / mudanças| Q
    V -->|Sim| W[G7 Release: 08-release + sldc-release-operations]
    W --> X[G8 Operations: 09-operations-feedback]
    X --> Y[Aprendizado operacional]
```

O desenho mostra o caminho completo possível, não uma sequência obrigatória para toda solicitação. O orquestrador seleciona o menor caminho que satisfaça o risco e o objetivo. Mudanças pequenas podem condensar gates com justificativa; uma dúvida pode terminar após investigação; protótipos retornam evidência ao design; bugs difíceis entram pelo diagnóstico.

### Relação entre prompts e skills

| Gate / momento | Prompt existente | Skill chamada pelo prompt ou roteador |
|---|---|---|
| Orquestração | [00-orchestrator](prompts/sldc/00-orchestrator.md) | [sldc-orchestrator](skills/sldc-orchestrator/SKILL.md) |
| G0 — Intake | [01-intake](prompts/sldc/01-intake.md) | [sldc-intake](skills/sldc-intake/SKILL.md) |
| G1 — Discovery | [02-discovery](prompts/sldc/02-discovery.md) | [sldc-reverse-engineering](skills/sldc-reverse-engineering/SKILL.md) e [sldc-domain-architecture](skills/sldc-domain-architecture/SKILL.md), conforme a investigação |
| G2 — Architecture | [03-architecture](prompts/sldc/03-architecture.md) | [sldc-domain-architecture](skills/sldc-domain-architecture/SKILL.md) |
| G3 — Contract & tests | [04-contract-tests](prompts/sldc/04-contract-tests.md) | [sldc-test-first](skills/sldc-test-first/SKILL.md) |
| G4 — Implementation | [05-implementation](prompts/sldc/05-implementation.md) | [sldc-implementation](skills/sldc-implementation/SKILL.md); test-first para mudanças de comportamento |
| G5 — Quality & security | [06-quality-security-review](prompts/sldc/06-quality-security-review.md) | [sldc-review-quality](skills/sldc-review-quality/SKILL.md) e [sldc-security-review](skills/sldc-security-review/SKILL.md), conforme risco |
| G6 — Human acceptance | [07-human-review](prompts/sldc/07-human-review.md) | Decisão humana; nenhuma skill aprova em nome da pessoa responsável |
| G7 — Release | [08-release](prompts/sldc/08-release.md) | [sldc-release-operations](skills/sldc-release-operations/SKILL.md) |
| G8 — Operations | [09-operations-feedback](prompts/sldc/09-operations-feedback.md) | [sldc-release-operations](skills/sldc-release-operations/SKILL.md) e runbooks aprovados |

### Skills transversais e caminhos alternativos

- **Decisões e especificação:** [sldc-grill-with-docs](skills/sldc-grill-with-docs/SKILL.md) → [sldc-to-spec](skills/sldc-to-spec/SKILL.md) → [sldc-to-tickets](skills/sldc-to-tickets/SKILL.md), quando aplicável.
- **Investigação:** [sldc-diagnosing-bugs](skills/sldc-diagnosing-bugs/SKILL.md) para bugs difíceis; [sldc-prototype](skills/sldc-prototype/SKILL.md) para responder perguntas com experimentos descartáveis.
- **Disciplinas especializadas:** crypto-agility/PQC, design system, scraping, reverse engineering, landing page, institutional site e visual-system extraction entram quando seus gatilhos correspondem ao escopo. Consulte o [catálogo de skills](skills/README.md).
- **Retrospectiva do processo:** [sldc-retro](skills/sldc-retro/SKILL.md) é acionada quando solicitada ou quando a pessoa pede avaliação do processo; não é aprovação automática nem substitui G8.

### Regras de leitura do fluxo

1. O prompt define a tarefa e o contrato de saída da etapa; a skill referenciada contém o procedimento canônico.
2. Skills especialistas podem ser acionadas dentro de um gate sem criar novos gates.
3. G6 é uma decisão humana sobre o diff exato; G7 só ocorre com autoridade explícita de release.
4. `PASS` exige evidência; `BLOCKED`, `WAIVED` e `N/A` precisam ser declarados com seus motivos.
5. O fluxo ALDC é separado e está documentado em [aldc/README.md](aldc/README.md); não confunda o ciclo de vida do agente com o SLDC que constrói seu runtime.

Consulte [docs/workflow.md](docs/workflow.md) para a definição detalhada de cada gate e [prompts/README.md](prompts/README.md) para o catálogo completo de prompts.

## 9. Maturidade e evolução da biblioteca

- [Comparação de maturidade com Matt Pocock](docs/assessment/2026-12-16-maturity-comparison.md)
- [Roadmap de melhoria](docs/assessment/improvement-roadmap.md)
- [Modelo conceitual de dados do SLDC](docs/domain/change-data-model.md) — proposto, sem runtime.
- [Piloto retrospectivo do modelo em projetos Napse](docs/assessment/2026-12-16-sldc-model-retrospective-pilot.md) — três PRs reais; não é validação operacional.
- [Padrão de autoria de skills](docs/skill-authoring.md)
- [Glossário do domínio](GLOSSARY.md)

O repositório valida automaticamente metadados, catálogos e links de entrada via GitHub Actions. Essa validação garante integridade documental, não qualidade comportamental ou enforcement de runtime.


## 10. Preparar um workspace novo ou existente

Use o bootstrap sem escolher stack, arquitetura, LLM ou harness por inferência:

```bash
python scripts/aldc.py init ../meu-projeto --mode empty
python scripts/aldc.py init ../projeto-existente --mode existing
```

O modo vazio exige diretório vazio. O modo existente preserva arquivos e skills já presentes. A instalação padrão copia skills para `.agents/skills/`; symlink é opcional. Para detalhes, limites e integração com Codex, Deep Agents ou outro harness, consulte [bootstrap de workspace](docs/workspace-bootstrap.md) e [contrato de adapters](docs/harness-adapters.md).

ALDC é independente do provedor de modelo. `aldc.config.toml` registra metadados de configuração, mas não autentica nem executa modelos. O runtime consumidor seleciona o provider/model e aplica permissões e aprovações fora do LLM.


## Contract documentation baseline (v0.1)

The contract-oriented documentation is organized under the requested project scope:

- Product specification: docs/product/specification.md
- Architecture and decisions: docs/architecture/architecture.md and docs/architecture/decisions/
- Engineering discipline: docs/engineering/development.md
- Domain and interface contracts: docs/interfaces/contracts.md
- OpenAPI draft and examples: docs/interfaces/api/
- Quality validation: docs/quality/validation.md
- Deployment and operations: docs/operations/deployment.md

These documents consolidate the current direction: ALDC is the engineering lifecycle authority; SLDC is its software-engineering domain; Deep Agents is the engineering harness; NAF remains the independent agent foundation. They are drafts and do not claim that APIs or enforcement mechanisms are implemented. Existing domain, workflow, governance and repository documents remain preserved.


## Contexto operacional e tarefas locais

O diretório .napse/ mantém contexto de continuidade, handoffs e tarefas versionadas do próprio repositório. Ele não é fonte normativa nem substitui ADRs, contratos, políticas, evidências ou o modelo de domínio.

- [Memória do projeto e instruções de uso](.napse/README.md)
- [Estado atual do ALDC](.napse/context/project-state.md)
- [Checkpoint e handoff](.napse/progress.md)
- [Roadmap de implementação](.napse/tasks/roadmap.md)
