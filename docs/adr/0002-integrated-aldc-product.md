# ADR-0002: Modelo de domínio e limites do ciclo de vida do ALDC

- **Status:** proposed
- **Date:** 2026-12-16
- **Decision owners:** repository maintainers
- **Scope:** domínio, ciclo de vida, execução, identidade de agentes e fronteiras de integração do ALDC
- **Depends on:** [ADR-0001 — ALDC como sistema integrado de controle e entrega de software e agentes](0001-library-versus-runtime.md)

## Context

O ADR-0001 estabelece o ALDC como produto integrado, modular e extensível para identificar, desenvolver, controlar e entregar software e agentes. Este ADR detalha decisões de domínio e arquitetura necessárias para transformar essa direção em um modelo coerente.

O ALDC é um sistema de identificação e controle do ciclo de vida de agentes e da implementação de software. Deve ser plug-and-play em repositórios novos e existentes. Um projeto pode conter vários softwares independentes, agentes e serviços compartilhados. O ALDC pode governar um ou vários repositórios/targets na mesma mudança quando o escopo exigir.

O ALDC possui seu próprio agente-orquestrador. Sua implementação adotará o ecossistema LangChain, com Deep Agents como harness, LangGraph como runtime e mecanismo central de workflow, e LangSmith como integração de observabilidade e avaliação. Essa escolha diz respeito ao próprio ALDC; não determina a tecnologia dos projetos gerenciados.

## Decisions

### 1. Agente e software são entidades distintas

- Um agente é uma entidade de domínio própria, relacionada ao software que o implementa.
- Um agente implementa dentro do escopo e dos critérios definidos para o software ao qual está vinculado. Não se presume que um agente implemente funcionalidades de vários softwares independentes.
- Um projeto pode conter vários agentes, softwares e serviços compartilhados.
- Dependências do agente devem ser explicitadas: softwares, APIs, bancos de dados, ferramentas MCP, modelos, provedores e demais componentes externos relevantes.
- Identidade do agente é distinta de sua implementação. Alterar modelo, provedor, framework ou ferramentas não altera, por si só, a identidade do agente. A continuidade da identidade deve ser preservada enquanto a entidade lógica continuar sendo a mesma.
- A gestão da identidade do agente será integrada ao NAF, que será a autoridade responsável por essa dimensão. O contrato preciso entre NAF e ALDC permanece a especificar.
- O modelo de dados deve permitir visualizar a composição e as alterações de componentes que determinam o comportamento do agente.

### 2. Versionamento e reconhecimento de versões

- Uma versão de agente deve referenciar os componentes que determinam seu comportamento, incluindo implementação, instruções, configuração, modelos, ferramentas, permissões, conexões e dependências aplicáveis.
- A troca de um componente comportamental deve ser representável mesmo quando o código principal não muda.
- Uma versão de software apta à produção exige cumprimento do fluxo e dos gates definidos, deploy realizado e aprovação humana de que o resultado está apto para produção.
- Outras categorias de versão, como versões de teste, normativas ou corporativas, precisam ser definidas conforme práticas e requisitos enterprise aplicáveis; este ADR não presume uma taxonomia completa.
- Imutabilidade universal de todas as versões e identificadores de composição imutáveis não são requisitos assumidos neste momento. A auditoria deve preservar informação suficiente para reconstruir o que foi avaliado e aprovado, sem impor rigidez desnecessária.

### 3. Change como unidade central de governança

- A entidade `Change` permanece como unidade central de governança, em continuidade ao modelo conceitual existente.
- Uma Change pode abranger alterações coordenadas em software, agentes, infraestrutura, permissões e múltiplos repositórios, quando isso fizer parte de um único resultado coerente.
- Uma Change pode conter múltiplas unidades de trabalho, commits, pull requests, execuções e tentativas.
- O planejamento deve permitir decompor trabalho e estimar esforço, custo, risco e dependências entre entregas e repositórios.
- Regimes exploratórios e de entrega/produção seguem regras distintas. Uma atividade exploratória não precisa cumprir os gates de produção, mas sua classificação e encerramento devem ser explícitos.
- Uma Change pode apresentar resultados parciais, entregas aprovadas e itens pendentes. **Não existe encerramento parcial da Change**: ela permanece aberta até cumprir suas condições de encerramento ou ser encerrada por um resultado terminal previsto pela política.
- O estado da Change deve representar seu andamento de forma inteligível. A taxonomia indicada na discussão inclui planejada, pendente, em execução, bloqueada, concluída, falhou e cancelada. A semântica e a compatibilidade desses estados com a máquina de estados já documentada em `docs/domain/change-data-model.md` precisam ser reconciliadas antes de congelar o schema.
- A semântica de rollback não será universalizada: depende do escopo, dos componentes afetados, do estado de dados/configuração/permissões e de um plano específico.

### 4. Execução

- `Execution` representa a execução de qualquer atividade do ciclo de vida sob controle do ALDC, não apenas uma chamada de agente.
- Uma Change pode originar múltiplas execuções e tentativas.
- Cada tentativa possui resultado próprio. Quando uma tentativa falha, a falha deve ser registrada com motivo, escopo afetado e evidências disponíveis; a falha não deve ser apagada ou sobrescrita pela tentativa seguinte.
- A recuperação ocorre em uma nova thread de trabalho, que referencia a tentativa que falhou, explica o motivo da falha e delimita o trabalho corretivo. A correção é executada como nova tentativa, preservando a relação entre Change, thread de recuperação e execução anterior.
- A falha de uma tentativa não encerra automaticamente a Change. A Change permanece aberta enquanto houver trabalho corretivo ou entregas exigidas. Seu estado consolidado reflete se há trabalho em execução, bloqueado ou ainda pendente; só alcança estado terminal quando os critérios de encerramento forem satisfeitos ou a Change for explicitamente cancelada/encerrada segundo a política.
- O registro de execução deve permitir entender o que foi solicitado, o que ocorreu, quais resultados foram produzidos e como isso afetou o estado da Change.
- Não se deve confundir a execução do agente-orquestrador do ALDC com a execução dos agentes gerenciados, nem com processos e ferramentas externas acionados durante o ciclo.
- A modelagem final deve evitar máquinas de estado redundantes ou contraditórias entre Change e Execution. A relação entre o estado consolidado da Change e os registros de tentativas será definida no refinamento do modelo.

### Política de repetição e escalonamento após falhas

- Cada falha de tentativa gera uma thread de recuperação vinculada à tentativa anterior, com explicação do motivo conhecido, escopo afetado e evidências disponíveis.
- A recuperação pode iniciar automaticamente uma nova tentativa, preservando integralmente o histórico e sem sobrescrever resultados anteriores.
- A repetição automática é limitada por uma política configurável, aplicável ao contexto da Change e ao tipo de operação. O ALDC não define um número universal de tentativas.
- Ao atingir o limite configurado, o ALDC interrompe novas tentativas automáticas e solicita decisão humana. A partir dessa autorização, o humano pode determinar novas tentativas sem limite numérico imposto pelo ALDC, inclusive decidir se a estratégia deve ser mantida ou alterada, ou se a Change deve ser encerrada/cancelada. Cada tentativa continua sujeita às políticas de segurança e autorização aplicáveis e deve ser registrada.
- O limite de repetição de trabalho corretivo é distinto das tentativas limitadas de verificação de uma condição externa; ambas devem respeitar rate limits e evitar loops indefinidos.


### 5. Suspensão, exclusão e identidade operacional

- O ciclo de vida precisa permitir suspender e excluir/aposentar um agente.
- Suspensão interrompe sua operação sem apagar sua identidade ou histórico. O retorno à operação exige nova autorização conforme a política aplicável.
- Exclusão/aposentadoria é distinta de suspensão e deve preservar os registros e evidências que precisem permanecer para auditoria.
- A distinção entre suspender a entidade agente, suspender uma instância e revogar permissões/capacidades deve ser representada sem colapsar conceitos diferentes. O contrato operacional exato permanece a definir com o NAF e os runtimes.

### 6. Limite entre entrega e operação em produção

- A responsabilidade central do ALDC é controlar o ciclo de vida de software e agentes até o deploy.
- O ALDC **também pode continuar atuando depois do deploy**, inclusive em produção, quando isso fizer sentido para determinado agente/projeto e estiver explicitamente configurado.
- A atuação pós-deploy não é obrigatória nem universal para todos os agentes gerenciados.
- A execução operacional e a observabilidade nativa do agente continuam pertencendo ao framework ou à plataforma operacional escolhida para aquele projeto.
- Quando habilitado, o ALDC pode integrar-se à camada de observabilidade selecionada para obter informações, avaliar condições e conduzir ações de ciclo de vida autorizadas.
- A fronteira exata entre acompanhamento pós-deploy, operação contínua e encerramento do ciclo de vida permanece aberta para refinamento. O ALDC não deve duplicar sem necessidade as funções de observabilidade e operação já fornecidas pelo runtime/plataforma.

### 7. Arquitetura do agente-orquestrador do ALDC

A implementação do próprio ALDC adotará o ecossistema LangChain:

- **Deep Agents:** harness do agente-orquestrador, incluindo planejamento, delegação, uso de ferramentas e gerenciamento de contexto.
- **LangGraph:** runtime e orquestração dos workflows, estado, persistência, interrupções e retomada.
- **LangChain:** abstrações e componentes para modelos, ferramentas e integração com o ecossistema.
- **LangSmith:** integração de primeira classe para tracing, observabilidade, avaliação e monitoramento; não é requisito para executar o ALDC.

O acoplamento ao ecossistema LangChain é uma decisão do produto ALDC. Não implica que os softwares ou agentes gerenciados precisem usar LangChain, LangGraph ou Deep Agents.

O agente-orquestrador não é a autoridade final do sistema. O Core do ALDC continua responsável por invariantes de domínio, políticas, autorização, transições válidas, auditoria e aceitação de evidências. Saídas do modelo e traces do LangSmith não constituem, isoladamente, prova de governança ou de sucesso operacional.

### 8. Tecnologias dos projetos gerenciados e contrato de adapters

- O ALDC não escolhe linguagem, framework, provedor de modelo ou ferramenta de implementação para o projeto gerenciado.
- O projeto e seus responsáveis definem a stack e o escopo técnico.
- O ALDC conduz o trabalho por contratos, adapters, capacidades declaradas, critérios de validação e evidências.
- O ALDC deve poder acompanhar uma migração entre frameworks — por exemplo, LangGraph para CrewAI — sem que seu próprio harness determine a arquitetura do projeto gerenciado.
- A compatibilidade de cada integração depende de adapter e capacidades reais; o ALDC não presume compreensão ou instrumentação universal de qualquer framework.
- Antes de executar uma operação, o adapter deve declarar e o ALDC deve validar capacidades, targets, permissões, pré-condições e tipo de resultado/evidência suportados. Adapter incompatível ou sem autorização deve ser recusado antes de produzir efeitos externos.
- O adapter deve retornar resultado estruturado da operação, incluindo sucesso, falha, bloqueio ou resultado parcial, além de referências aos artefatos/evidências disponíveis. Relatórios de teste só são exigidos quando critérios de aceitação, política ou solicitação prévia os determinarem.

### 9. Evidências e observabilidade

- Evidências relevantes devem identificar origem, produtor, instante de produção, objeto avaliado e informação de integridade/proveniência.
- O formato e a suficiência da evidência dependem do tipo de afirmação, do risco e do escopo do projeto. Relatórios de teste não são obrigatórios em todos os casos, salvo quando exigidos previamente por requisitos, política ou critérios de aceitação.
- Declarações do agente e dados de observabilidade podem ser registrados, mas não devem ser tratados automaticamente como comprovação suficiente de fatos externos.
- LangSmith é uma fonte/integrador possível de dados de tracing, execução e avaliação; não é a fonte normativa do estado da Change nem substitui o registro de evidências do ALDC.
- O ALDC deve continuar capaz de executar e aplicar sua governança básica sem LangSmith.
- OpenTelemetry e outras plataformas de observabilidade podem ser usadas por adapters conforme a arquitetura do projeto.
- Quando não for possível verificar uma condição, o ALDC deve registrar a não verificação e aplicar tentativas de verificação limitadas e configuráveis, respeitando rate limits e evitando loops indefinidos. Se a condição continuar sem comprovação, o estado não pode ser convertido em sucesso.

## Consequences

- O domínio precisa representar projeto, software, agente, identidade, implementação, composição, dependências, versões, Change, WorkUnits, Execution, artefatos, deploy e operação sem confundir essas entidades.
- A modelagem de Change precisa suportar coordenação multi-repositório e múltiplas execuções sem permitir encerramento parcial.
- O ALDC terá dependência arquitetural deliberada do ecossistema LangChain para seu próprio agente-orquestrador, enquanto adapters mantêm a capacidade de trabalhar com tecnologias externas nos projetos gerenciados.
- NAF será integrado como autoridade de identidade de agentes; seu contrato com o ALDC ainda precisa ser especificado.
- Observabilidade externa enriquece o ALDC, mas o estado normativo e a trilha de governança permanecem sob controle do ALDC.
- A capacidade de atuação pós-deploy é configurável e precisa ser delimitada por projeto/agente.
- Nenhuma capacidade descrita neste ADR é considerada implementada apenas por estar documentada.

## Questões ainda abertas para a Fase 0

1. Contrato de identidade e sincronização entre NAF e ALDC.
2. Semântica precisa dos estados da Change e relação com Execution, preservando o modelo Change já aprovado.
3. Regras de suspensão, reativação, exclusão/aposentadoria e revogação de permissões.
4. Fronteira configurável entre deploy, acompanhamento pós-deploy e operação contínua.
5. Contrato canônico de evidência por classe de afirmação e política de suficiência.
6. Estratégia de integração de observabilidade (LangSmith, OpenTelemetry ou outras), incluindo capacidades mínimas e comportamento sem backend externo.
7. Semântica de coordenação de uma Change que abrange vários repositórios, incluindo autorização, dependências, resultados parciais e encerramento.
8. Critérios enterprise para categorias de versão além da versão de produção.

## Validation scenarios

O modelo e a arquitetura devem demonstrar, no mínimo:

1. Adotar o ALDC em repositório novo e em repositório existente.
2. Gerenciar projeto com múltiplos softwares, agentes e serviços compartilhados.
3. Preservar a identidade do agente ao trocar modelo, provedor, framework ou ferramentas.
4. Representar explicitamente dependências do agente e mudanças em sua composição comportamental.
5. Coordenar uma Change que abrange vários repositórios, com múltiplos commits, PRs, execuções e resultados parciais, sem encerramento parcial.
6. Migrar um projeto gerenciado de LangGraph para CrewAI enquanto o ALDC continua usando seu próprio harness LangGraph/Deep Agents.
7. Suspender um agente, exigir nova autorização para reativação e preservar identidade/histórico.
8. Recuperar uma execução interrompida do agente-orquestrador por meio do estado persistido do LangGraph, sem repetir efeitos externos indevidamente.
9. Impedir que o ALDC declare sucesso quando uma condição necessária não foi verificada, após tentativas limitadas de verificação.
10. Executar a governança básica sem LangSmith e, quando conectado, enriquecer o contexto com tracing e avaliação.
11. Permitir atuação pós-deploy para um agente explicitamente configurado, sem exigir essa capacidade para todos os agentes.
12. Aplicar os gates e aprovações humanas exigidos ao próprio desenvolvimento do ALDC.
13. Recusar adapter incompatível ou sem autorização antes de executar qualquer efeito externo.

## Relationship to existing domain model

Este ADR não descarta nem substitui automaticamente o modelo conceitual existente em `docs/domain/change-data-model.md`. As entidades e invariantes já aprovadas — incluindo Change, ScopeRevision, ChangeWorkUnit, Claims, Evidence, Verification, PolicyEvaluation, ObligationInstance, GateEvaluation, Actor, AuthorityDecision, AuthorizationGrant, Waiver, ArtifactReference e GovernanceEvent — devem ser preservadas onde compatíveis.

O refinamento deve mapear o modelo existente para o domínio unificado de software e agentes, identificar lacunas e resolver conflitos de semântica antes de atualizar o modelo de dados. Não criar um segundo conceito concorrente de Change.

