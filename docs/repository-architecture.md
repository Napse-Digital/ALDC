# Arquitetura do produto ALDC e do repositório

## Papel do produto

O ALDC é um produto open source, integrado, modular e extensível para identificar, conduzir, controlar e verificar o ciclo de vida de software e agentes. Deve ser plug-and-play em projetos novos e existentes, sem impor a stack tecnológica dos projetos gerenciados.

O produto inclui Core de domínio e governança, orquestração de workflows, execução autorizada, adapters, verificação, evidências e interfaces. Documentos, prompts e skills especificam e orientam o trabalho, mas não substituem o enforcement executável do produto.

## Arquitetura do orquestrador ALDC

O próprio agente-orquestrador do ALDC usa o ecossistema LangChain:

- **Deep Agents:** harness do orquestrador, responsável por planejamento, delegação, ferramentas e gerenciamento de contexto.
- **LangGraph:** runtime e motor de workflow, com estado, persistência, interrupções e retomada.
- **LangChain:** abstrações e componentes para modelos, ferramentas, middleware e integrações.
- **LangSmith:** integração opcional para tracing, observabilidade, avaliação e monitoramento. Não é requisito para executar o Core nem fonte normativa de governança.

O Core do ALDC é a autoridade para identidade referenciada, domínio, políticas, autorizações, transições válidas, auditoria e aceitação de evidências. O agente-orquestrador propõe e executa operações autorizadas; não pode conceder autoridade a si próprio. Traces do LangSmith e saídas de modelos não provam isoladamente que uma obrigação foi cumprida.

## Projetos gerenciados e adapters

A stack do projeto gerenciado é definida pelos responsáveis pelo projeto, não pelo ALDC. O projeto pode usar qualquer linguagem, framework, provedor de modelos, runtime, CI/CD, banco, infraestrutura, API ou ferramenta compatível com os adapters disponíveis.

O harness e o runtime do ALDC não impõem LangChain, LangGraph ou Deep Agents aos agentes e softwares gerenciados. Um projeto CrewAI, por exemplo, pode ser governado por um ALDC cujo próprio orquestrador usa LangGraph.

Cada adapter declara, antes de ser usado:
- capacidades que realmente implementa;
- targets e tipos de recurso suportados;
- pré-condições e permissões exigidas;
- operações disponíveis e seus efeitos;
- limitações, erros e comportamento de recuperação;
- evidências que consegue produzir ou consultar;
- garantias de idempotência e testes de conformidade aplicáveis.

Uma capacidade não declarada ou incompatível não pode ser executada. O Core mantém políticas e invariantes; adapters traduzem contratos para sistemas externos, sem redefinir regras de autoridade.

## Domínio e unidade de governança

`Change` é a unidade central de governança. Uma Change pode coordenar alterações em vários softwares, agentes, serviços, permissões, infraestrutura e repositórios quando compõem um único resultado coerente. Pode conter várias unidades de trabalho, commits, pull requests, execuções e tentativas.

Uma Change pode exibir resultados parciais, mas não é encerrada parcialmente. Seu encerramento depende das condições terminais aplicáveis ao regime e à política.

### Recuperação de falhas

Cada tentativa mantém seu próprio resultado e histórico. Uma falha abre uma nova thread de recuperação vinculada à tentativa anterior, com motivo, escopo afetado e evidências disponíveis. O ALDC pode iniciar automaticamente uma nova tentativa, sem apagar a falha anterior. As repetições automáticas obedecem a um limite configurável por contexto e tipo de operação; ao atingir esse limite, a automação para e solicita decisão humana. Após a autorização, o humano pode determinar novas tentativas sem limite numérico imposto pelo ALDC, mantendo-se os controles de segurança, autorização e auditoria. Esse controle é separado das tentativas limitadas de verificação de condições externas. A Change permanece aberta enquanto houver trabalho corretivo ou entregas exigidas, sem encerramento parcial.


O domínio distingue:
- projeto e targets;
- software e serviços;
- identidade do agente e suas implementações;
- versões e componentes comportamentais;
- Change, WorkUnits e execuções;
- artefatos, deploys, evidências e decisões de autoridade.

Trocar modelo, provedor, framework ou ferramentas não altera automaticamente a identidade lógica do agente. A identidade será integrada ao NAF; o contrato de sincronização ainda precisa ser especificado.

## Ciclo de vida e operação

O ALDC governa o ciclo de vida até o deploy como responsabilidade central. Pode continuar atuando após o deploy para agentes/projetos explicitamente configurados, mas não precisa monitorar continuamente todos os agentes em produção.

A execução operacional e a observabilidade nativa pertencem ao framework ou plataforma escolhida pelo projeto. O ALDC pode integrar-se a essa camada por adapters, consultar evidências e executar ações de ciclo de vida autorizadas. Não deve duplicar sem necessidade a operação que já oferece o runtime.

A atuação pós-deploy, suspensão, reativação, aposentadoria e revogação são capacidades com escopo e autoridade explícitos. Suspender interrompe a operação sem apagar identidade ou histórico; reativar exige nova autorização.

## Camadas de autoridade

1. **Domain & Core:** identidade referenciada, Change, targets, versões, relações, estados e invariantes.
2. **Policy & Governance:** políticas, autoridade, escopos, aprovações, waivers e gates.
3. **Lifecycle Engine:** workflows SLDC/ALDC, dependências, handoffs, interrupção, retomada e encerramento.
4. **Execution & Adapters:** operações autorizadas em repositórios, ferramentas, CI/CD, runtimes e ambientes.
5. **Quality & Verification:** critérios definidos para o projeto, testes e verificações exigidas.
6. **Audit & Evidence:** proveniência, resultados, decisões, aprovações e histórico.
7. **Interfaces & Distribution:** CLI, API, bootstrap, configuração, instalação e atualização.

Prompts e skills são mecanismos de orientação e procedimento, não fontes de autoridade. Nenhuma saída de agente, arquivo externo ou ferramenta pode alterar políticas ou permissões por si só.

## Organização do repositório

| Diretório | Conteúdo |
|---|---|
| `docs/` | Arquitetura, domínio, workflows, políticas e critérios |
| `adr/` ou `docs/adr/` | Decisões arquiteturais versionadas |
| `standards/` | Padrões técnicos e arquiteturais reutilizáveis |
| `governance/napse/` | Contratos e políticas Napse |
| `aldc/` | Ciclo de vida, fronteiras e contratos de agentes |
| `skills/` | Procedimentos especializados |
| `prompts/` | Prompts versionados e testáveis |
| `templates/` | Estruturas de artefatos |
| `examples/` | Exemplos didáticos e cenários de referência |

## Estados de publicação

Todo padrão, prompt ou contrato deve indicar estado:
- `draft`: rascunho, não aplicar como política;
- `proposed`: submetido para revisão;
- `approved`: aprovado no escopo declarado;
- `deprecated`: substituído, com caminho de migração;
- `retired`: fora de uso, preservado para histórico.

## Regras de evolução

- Não alterar contrato aprovado sem versão, changelog, análise de compatibilidade e migração.
- Não elevar rascunho a norma apenas por estar no Git.
- Não duplicar a mesma regra em prompts, skills e políticas; referenciar a fonte normativa.
- Adapters declaram capacidade; políticas e autoridade permanecem no Core.
- Separar requisitos universais do produto, perfis Napse e políticas específicas do consumidor.
- Cada alteração deve trazer teste ou evidência de que o artefato continua válido.

## Estado de implementação

Esta arquitetura descreve o produto-alvo. Não afirma que todos os módulos, adapters, controles ou integrações já estejam implementados. A maturidade de cada capacidade deve ser demonstrada por testes e evidências.
