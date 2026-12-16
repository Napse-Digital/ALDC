# ADR-0001: ALDC como sistema integrado de controle e entrega de software e agentes

- **Status:** accepted
- **Date:** 2026-12-16
- **Decision owners:** repository maintainers
- **Scope:** arquitetura fundacional do produto ALDC e do seu próprio ciclo de engenharia
- **Replaces:** decisão anterior registrada neste arquivo sobre manter apenas uma biblioteca normativa

## Context

O ALDC está na Fase 0: definição de requisitos, domínio e arquitetura de referência. Portanto, decisões anteriores que tratavam o projeto como uma biblioteca de definições não constituem uma restrição arquitetural válida para o produto que está sendo especificado.

O objetivo do ALDC é ser um sistema open source, plug-and-play e reutilizável, capaz de identificar, conduzir, controlar, verificar e registrar o ciclo de vida de software e agentes, em projetos e repositórios novos ou existentes. Sua responsabilidade central cobre o trabalho até o deploy verificado no ambiente-alvo declarado. O ALDC também pode continuar atuando após o deploy para agentes/projetos explicitamente configurados, sem se tornar um monitor obrigatório de toda implantação.

O sistema também deve respeitar os requisitos de governança definidos pela Napse para o desenvolvimento e a operação do próprio ALDC. Esses requisitos não podem existir apenas como recomendações em prompts ou documentos: quando aplicáveis, precisam ser representados em políticas, gates, autorizações e evidências executáveis.

Uma distinção permanece essencial: o ALDC pode controlar e verificar operações sob sua autoridade, mas não pode afirmar que um deploy foi concluído quando o ambiente externo, as credenciais, a infraestrutura ou um provedor indisponível impediram a operação. Nesses casos, a entrega permanece bloqueada ou incompleta, com causa e evidência explícitas. Ausência de evidência nunca equivale a sucesso.

## Requirements and constraints

- **Lifecycle coverage:** suportar o ciclo de vida de software e agentes até o deploy verificado; permitir, de forma configurável, atuação pós-deploy, suspensão, reativação, aposentadoria e revogação quando aplicáveis.
- **Delivery outcome:** uma mudança só pode ser declarada entregue quando os critérios de aceitação forem satisfeitos, o deploy no alvo declarado tiver sido concluído e as verificações pós-deploy exigidas tiverem produzido evidência válida. Um pipeline iniciado ou um artefato compilado não equivalem a deploy concluído.
- **Code quality:** estabelecer gates verificáveis e configuráveis para os critérios de qualidade, segurança, revisão e rastreabilidade definidos para o projeto. Testes, análise estática, scanners e relatórios são exigidos conforme critérios de aceitação e políticas aplicáveis; não existe obrigação universal de produzir um relatório de teste quando isso não tiver sido definido previamente. Código que falhe um controle obrigatório não pode avançar como entrega aprovada.
- **Clean engineering:** preservar mudanças mínimas e justificadas, eliminar artefatos temporários e resíduos de trabalho, manter histórico e estrutura coerentes e impedir que a conclusão de uma mudança deixe branches, PRs ou recursos operacionais abandonados quando o fluxo exigir seu encerramento.
- **Governance:** o desenvolvimento, a revisão, a autorização, a liberação e a operação do próprio ALDC devem respeitar os requisitos de governança Napse aplicáveis. Os controles devem ser executáveis e comprováveis, com autoridade explícita, aprovação humana nos gates exigidos, segregação de permissões e trilha de auditoria.
- **Portability:** funcionar em projetos e repositórios novos e existentes sem impor linguagem, framework, provedor de modelo, runtime, CI/CD, cloud ou plataforma de deploy aos projetos gerenciados. A implementação do próprio orquestrador ALDC adota LangChain, Deep Agents e LangGraph, conforme ADR-0002.
- **Open source:** interfaces, contratos, capacidades, limites, critérios de conformidade, processo de contribuição e proveniência das releases devem ser públicos e versionados.
- **Autonomy and cost:** priorizar execução local-first quando tecnicamente possível; nenhum serviço proprietário, telemetria ou cloud deve ser requisito obrigatório do Core.
- **Honest capability boundary:** cada integração deve declarar capacidades, pré-condições e limitações. O ALDC não pode prometer deploy em um alvo para o qual não possua integração compatível e autorização suficiente.
- **Dogfooding:** o próprio ALDC deve passar pelo ciclo que oferece, usando suas políticas, gates, evidências e processos de release aplicáveis.

## Decision

Definir o ALDC como um **produto integrado, modular e extensível**, com uma distribuição oficial e um repositório principal. O produto inclui os mecanismos necessários para orquestrar e controlar o ciclo de vida, aplicar políticas, executar operações autorizadas, validar qualidade, realizar deploy e verificar a entrega.

A arquitetura deve separar responsabilidades por módulos e contratos explícitos. Essa separação não implica fragmentar o produto em repositórios ou serviços independentes. O agente-orquestrador do ALDC usa Deep Agents como harness, LangGraph como runtime/workflow engine e componentes LangChain para modelos e ferramentas. LangSmith é uma integração opcional de tracing, observabilidade e avaliação, nunca requisito para executar o Core. Essa escolha interna não é imposta aos projetos gerenciados. A topologia física — um ou vários processos, serviços auxiliares ou executores remotos — será definida por requisitos demonstráveis de segurança, isolamento, disponibilidade, escala ou operação, e não por preferência abstrata.

A decomposição lógica inicial inclui:

1. **Domain & Core:** entidades, identidade, mudanças, versões, estados, invariantes, relações e modelo de evidências.
2. **Lifecycle Engine:** orquestração dos ciclos SLDC e ALDC, transições, dependências, handoffs, retomada e encerramento.
3. **Policy & Governance:** políticas, autoridade, escopos, aprovações, waivers, segregação de funções e gates obrigatórios.
4. **Quality & Verification:** critérios de aceitação, testes, análise estática, segurança, qualidade de código, conformidade e verificações pós-deploy.
5. **Execution & Deployment:** execução controlada de comandos e workflows, gestão de ambientes-alvo e operações de release/deploy sob autorização.
6. **Adapters & Integrations:** contratos e implementações para repositórios, ferramentas de engenharia, harnesses, runtimes, CI/CD, registries e plataformas de deploy.
7. **Audit & Evidence:** proveniência, logs relevantes, resultados verificáveis, decisões, aprovações e trilha de auditoria.
8. **Interfaces & Distribution:** CLI, API, bootstrap, configuração, instalação, atualização e documentação operacional.

Esses módulos são fronteiras conceituais iniciais. A Fase 0 deve validá-las contra cenários reais antes de congelar pacotes, linguagens, processos ou topologia de execução.

### Delivery and quality invariants

- O ALDC deve tratar uma mudança como uma unidade rastreável de trabalho, vinculando requisitos, decisões, código, revisões, testes, artefatos, release, deploy e evidências.
- Cada etapa deve ter pré-condições, autoridade, resultado esperado e evidência verificável.
- Gates obrigatórios não podem ser ignorados por prompts, instruções de agente ou declarações textuais de conclusão.
- Aprovação humana deve ser exigida nos pontos definidos pela governança aplicável; agentes e automações não podem conceder a si próprios autoridade que não receberam.
- Falha, ausência de credencial, ambiente incompatível, integração indisponível ou evidência incompleta devem resultar em estado explícito de bloqueio, falha ou incompletude — nunca em sucesso presumido.
- Deploy concluído exige confirmação do mecanismo de deploy e verificações pós-deploy definidas para o alvo. Quando aplicável, deve existir estratégia de rollback ou recuperação testável.
- A conclusão do ciclo inclui limpeza e encerramento dos recursos temporários e artefatos de coordenação previstos pelo workflow, sem apagar evidências necessárias à auditoria.

### Adapter and extension rules

- O Core define invariantes de domínio, estados e autoridade; adapters não podem enfraquecê-los nem contorná-los.
- Contratos de integração devem definir capacidades, targets, pré-condições, autorização, resultados, erros, idempotência quando aplicável, evidências e testes de conformidade. O ALDC deve validar compatibilidade e autorização antes de executar efeitos externos.
- Cada adapter traduz a semântica do sistema externo e declara precisamente o que consegue executar e verificar.
- Regras que alterem autoridade, risco, critérios de qualidade ou significado de uma decisão pertencem ao modelo de políticas do ALDC, não a uma implementação oculta em adapter.
- Adapters oficiais fazem parte do produto e passam pelos controles SLDC e de governança aplicáveis. Extensões de terceiros podem ser opcionais, mas não podem declarar conformidade sem passar pelos contratos e testes publicados.
- Nenhuma integração pode simular sucesso, descartar silenciosamente falhas ou declarar capacidade que não implementa.

### Napse governance boundary

Os requisitos de governança Napse aplicáveis ao próprio projeto ALDC são requisitos do produto e do seu processo de engenharia, não meras sugestões. Devem ser identificados na Fase 0 e mapeados para controles, autoridades, aprovações, gates e evidências.

Para consumidores externos, o ALDC deve permitir políticas e perfis de governança configuráveis. Requisitos específicos da Napse só se tornam obrigatórios fora do escopo do próprio projeto quando o consumidor adotar explicitamente o perfil ou contrato Napse correspondente. A configuração não pode desativar controles universais de integridade, autorização e veracidade das evidências.

## Explicit non-goals

- Não impor que todos os componentes executem em um único processo.
- Não exigir instalação de todas as integrações para usar o Core.
- Não exigir cloud, serviços proprietários ou telemetria.
- Não impor aos projetos gerenciados o harness, runtime, linguagem ou provedor usados pelo próprio orquestrador ALDC.
- Não afirmar deploy universal sem integração, ambiente, credenciais, autorização e evidências compatíveis.
- Não tratar documentação, prompts ou skills como substitutos de enforcement executável.

### Managed-project technology boundary

O ALDC não seleciona a stack dos projetos consumidores. Adapters declaram capacidades e limites para interagir com frameworks, repositórios, ferramentas, runtimes, CI/CD e plataformas de deploy distintos. Um projeto pode usar CrewAI, por exemplo, enquanto o orquestrador ALDC continua executando sobre Deep Agents e LangGraph.

### Post-deployment boundary

Deploy verificado é o marco central de entrega. A operação posterior permanece primariamente sob o framework/plataforma operacional do projeto. Quando configurado, o ALDC pode consumir sua observabilidade e executar atividades autorizadas de ciclo de vida; essa atuação não é universal nem substitui a operação nativa.

## Consequences

- O ALDC assume responsabilidade pelo resultado do ciclo sob seu escopo: qualidade verificada e entrega/deploy confirmados, ou bloqueio/falha explicitamente demonstrados.
- O produto exige mecanismos executáveis de governança, qualidade, execução, deploy, verificação e auditoria; uma biblioteca de documentos isolada não satisfaz o objetivo.
- A arquitetura integrada aumenta a responsabilidade de manutenção e compatibilidade do projeto principal. Modularidade, contratos, testes de conformidade e dependências opcionais são obrigatórios para controlar esse custo.
- A Fase 0 precisa definir o modelo de domínio, matriz de autoridade, catálogo de gates, critérios de qualidade, contrato de deploy, modelo de evidências, perfis de governança e critérios de aceitação do beta.
- Nenhuma capacidade é considerada implementada apenas por estar descrita neste ADR. A conformidade será demonstrada por testes, execução e evidências no próprio repositório e em cenários de referência.

## Validation scenarios

A arquitetura deve ser validada, no mínimo, contra:

1. Criar um software novo em repositório vazio e conduzi-lo até deploy verificado.
2. Alterar um sistema existente sem perder rastreabilidade ou controles.
3. Desenvolver e liberar um agente com ferramentas e acesso a dados externos.
4. Alterar e versionar um agente, preservando identidade, configuração, permissões e evidências.
5. Migrar de harness ou provedor sem acoplar o domínio ao fornecedor.
6. Bloquear uma mudança que falhe em qualidade, segurança ou aprovação obrigatória.
7. Executar deploy, verificar o ambiente e demonstrar rollback ou recuperação quando necessário.
8. Suspender ou revogar agente, credenciais e capacidades sob autoridade adequada.
9. Impedir declaração de entrega quando o deploy ou a verificação pós-deploy falhar.
10. Encerrar um experimento que nunca chega à produção sem deixar estado ou recursos falsamente apresentados como concluídos.
11. Aplicar os requisitos de governança Napse ao desenvolvimento, revisão e release do próprio ALDC.

## Phase 0 acceptance

A Fase 0 só estará concluída quando os requisitos e cenários acima estiverem traduzidos em arquitetura de referência, modelo de domínio, fronteiras e contratos dos módulos, matriz de capacidades dos adapters, modelo de autoridade e aprovação, catálogo de gates de qualidade e segurança, ciclo de deploy/verificação/rollback, modelo de evidências e critérios verificáveis de aceitação do beta.
