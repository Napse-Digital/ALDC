# Modelo conceitual de domínio e dados do ALDC (SLDC + ALDC)

- **Status:** proposed
- **Versão do modelo:** 0.1.0
- **Escopo:** domínio compartilhado de governança de mudanças de software e agentes (SLDC + ALDC)
- **Base normativa:** decisões D1–D9 do ADR-001, revisão 1
- **Natureza:** modelo conceitual; não define banco, ORM, serialização ou runtime

> Este documento especifica o domínio que os consumidores do SLDC devem conseguir representar. Não afirma que exista um policy engine, um runtime ou enforcement implementado. A aprovação deste modelo depende de revisão e validação por cenários.

## 1. Objetivo e limites

O SLDC governa mudanças de engenharia. Sua unidade central é `Change`, não issue, branch, commit, pull request ou release.

O modelo precisa representar separadamente:

1. a identidade, intenção e escopo do trabalho;
2. os fatos disponíveis e as avaliações contextuais;
3. as afirmações sobre o sistema e o conhecimento que as sustenta;
4. as políticas aplicáveis e as obrigações derivadas;
5. a avaliação dos controles e gates;
6. os atores, papéis e decisões de autoridade;
7. os artefatos técnicos e a trilha de auditoria.

O modelo permanece independente das tecnologias dos projetos gerenciados. GitHub, GitLab, CI, ferramentas de teste, sistemas de tickets, frameworks de agentes e runtimes são provedores ou consumidores de artefatos e eventos; não definem a semântica do domínio. O agente-orquestrador do próprio ALDC usa Deep Agents/LangGraph/LangChain, conforme ADR-0002, sem impor essa stack aos projetos consumidores.

Este documento deriva das decisões D1–D9 do ADR-001 Rev. 1. O repositório já contém um ADR-0001 distinto, sobre separação entre biblioteca e runtime. Este modelo não reutiliza nem altera a identidade daquele ADR. O registro canônico do ADR-001 de governança deve ser mantido como decisão própria.

## 2. Visão do domínio

```mermaid
flowchart TB
    C["Change"] --> SR["ScopeRevision"]
    C --> CU["ChangeWorkUnit"]
    C --> CR["ChangeRelation"] --> C2["Related Change"]
    C --> TR["TargetRef"]
    TR --> GP["GovernanceProfile"]
    C --> GF["ContextFact"]
    C --> CA["ChangeAssessment"]
    C --> CL["Claim"]
    C --> AR["ArtifactReference"]
    C --> PE["PolicyEvaluation"]
    C --> AD["AuthorityDecision"]
    C --> GE["GovernanceEvent"]

    SR --> AR
    SR --> CA
    GF --> EV["Evidence"]
    GF --> PS["PolicyInputSnapshot"]
    CA --> PS
    CL --> PS

    CL --> CEL["ClaimEvidenceLink"]
    EV --> CEL
    CL --> V["Verification"]
    EV --> V

    POL["PolicySet / PolicyVersion"] --> PR["PolicyRule"]
    INV["NonWaivableInvariant"] --> POL
    PR --> PE
    PE --> PS
    PE --> OI["ObligationInstance"]
    PE --> AP["ApplicabilityDecision"]
    GP --> EB["EnforcementBinding"]
    OI --> EB
    OI --> OE["ObligationEvaluation"]
    AP --> OE
    OE --> GEVAL["GateEvaluation"]

    ACT["Actor"] --> RA["RoleAssignment"]
    ACT --> AD["AuthorityDecision"]
    AD --> AG["AuthorizationGrant"]
    AD --> W["Waiver"]
    OI --> W

    SR --> GE
    PE --> GE
    V --> GE
    AD --> GE
```

O diagrama mostra relações semânticas. Não determina agregados de persistência nem obriga uma implementação relacional.

## 3. Contextos e entidades

### 3.1 Change — unidade de governança

Identifica uma unidade coerente de trabalho de engenharia.

Atributos semânticos:

| Atributo | Significado |
|---|---|
| `change_id` | Identidade única e estável. |
| `regime` | `exploratory` ou `delivery`. |
| `intent` | Problema, hipótese ou objetivo declarado. |
| `lifecycle_state` | Estado da máquina de ciclo de vida da Change. |
| `created_by` | Actor que iniciou o registro. |
| `created_at` | Momento de criação. |
| `derived_from` | Relação opcional com uma Change de origem. |
| `targets` | Referências tipadas a sistemas, produtos, repositórios, ambientes ou destinos pretendidos. |

Regras:

- Uma Change exploratória não é convertida in-place em delivery. A promoção cria uma nova Change delivery com relação `derived_from`.
- Uma Change exploratory pode terminar em `closed` sem integração.
- Uma Change delivery possui escopo de integração explícito e obrigações conforme o contexto.
- Issue, branch, commit, PR e release são referências ou artefatos associados; não são a Change.
- O ciclo de vida da Change não é o estado de seus gates.

Um TargetRef identifica um destino técnico ou operacional por tipo, provedor e identificador estável (por exemplo, repositório, serviço, ambiente, registry ou projeto). O nome do target não deve ser usado como substituto do seu escopo ou do GovernanceProfile aplicável.

O estado consolidado da Change usa o vocabulário acordado para o produto: `planned`, `pending`, `running`, `blocked`, `completed`, `failed` e `cancelled`. A semântica e as transições permitidas devem ser especificadas por regime e política, sem confundir o estado da Change com resultados de gates, verificações ou tentativas individuais. Uma Change pode mostrar entregas parciais, mas não admite encerramento parcial: permanece aberta até atingir uma condição terminal válida. O histórico de fases e decisões anteriores deve continuar rastreável por eventos e artefatos, sem exigir que cada fase seja um estado principal da Change.

### 3.2 ScopeRevision — versão imutável do escopo

O escopo é versionado, não sobrescrito em um campo mutável da Change.

Atributos semânticos:

- identificador da revisão e Change proprietária;
- sequência ou predecessor;
- fronteira incluída e excluída;
- componentes, arquivos, interfaces, contratos, dados e comportamentos afetados;
- consumidores externos e dependências conhecidas;
- targets e ambientes relevantes;
- referência ao snapshot/digest dos objetos conhecidos;
- autor, momento e justificativa da revisão.

Uma nova definição material de escopo cria uma nova ScopeRevision. Evidências e decisões devem referenciar a revisão e os objetos exatos que avaliaram.

A revisão do escopo não precisa corresponder a um único commit. Pode cobrir um conjunto de commits, arquivos, configurações, infraestrutura ou comportamento observado. Uma Change pode abranger vários targets/repositórios quando existe uma única intenção e uma fronteira coerente de aceitação. O número de repositórios, por si só, não cria múltiplas Changes.

Quando diferentes partes têm ciclos próprios de aceitação, autorização, integração ou release, devem ser representadas como Changes distintas, ligadas por relações explícitas. Essa separação decorre da independência de governança, não da organização física do código.

#### 3.2.1 ChangeWorkUnit — decomposição opcional de execução

Representa uma unidade de planejamento/execução dentro de uma Change, por exemplo uma tarefa direcionada a um repositório ou subsistema.

Atributos semânticos:

- identificador e Change proprietária;
- objetivo e subescopo;
- target/repositório de execução;
- dependências com outras WorkUnits;
- estado de execução;
- ArtifactReferences produzidas;
- evidências locais e limitações.

WorkUnits podem formar um DAG para permitir execução sequencial ou paralela. Elas não são automaticamente Changes independentes e não recebem, por padrão, uma segunda máquina completa de aceitação/autorização. Os gates e a aceitação continuam pertencendo à Change que coordena o resultado.

Quando uma WorkUnit precisa de aceitação, autoridade, integração ou release independentes, ela deve ser representada como outra Change, com relação explícita à Change coordenadora.

#### 3.2.2 ChangeRelation — relação entre Changes independentes

Representa dependência ou coordenação entre Changes distintas. Relações úteis incluem `depends_on`, `coordinates_with` e `supersedes`. `derived_from` permanece a relação de linhagem específica da promoção exploratory → delivery.

A relação registra direção, escopo, justificativa e estado. Uma Change bloqueadora não pode ser considerada concluída apenas porque a Change dependente passou seus controles locais. Dependências precisam formar um grafo acíclico quando determinarem ordem de execução ou integração.

### 3.3 GovernanceProfile — capacidades e restrições do ambiente

Descreve as condições de governança disponíveis em uma organização, projeto, repositório ou target.

Exemplos:

- CI disponível e controles que executa;
- branch protection e permissões nativas;
- ambientes de sandbox ou staging;
- identidade dos atores e disponibilidade de revisão humana;
- mecanismos de retenção e auditoria;
- capacidade de bloquear merge, publicação ou execução;
- controles compensatórios realmente disponíveis.

O GovernanceProfile informa capacidade e restrições. Não classifica a Change como segura, insegura, simples ou crítica. A ausência de uma capacidade não reduz a obrigação normativa: exige mecanismo compensatório válido ou mantém o controle bloqueado.

Uma Change multi-target pode estar sujeita a vários GovernanceProfiles, vinculados aos targets e às versões relevantes. A avaliação não deve presumir que todos os repositórios possuem a mesma CI, proteção, owner, capacidade de bloqueio ou autoridade. Um profile é fotografia de capacidade; a avaliação precisa registrar qual versão foi considerada para cada target.

### 3.4 ContextFact — fato contextual atômico

Representa uma informação sobre o sistema, ambiente ou mudança que pode ser usada na avaliação normativa.

Atributos semânticos:

- sujeito e propriedade descritos;
- valor observado ou declarado;
- origem e método de obtenção;
- Actor, ferramenta ou fonte responsável;
- momento da observação e período de validade, quando aplicável;
- proveniência e referência à evidência de origem;
- estado de validação e limitações.

A origem deve distinguir, no mínimo, observação por ferramenta, declaração humana, inferência/análise e proposta de agente. Origem não é sinônimo de confiabilidade.

Um fato proposto por agente não se torna entrada normativa apenas por ter sido registrado. A validação depende de regra explícita, proveniência e autoridade apropriada. Fatos incompletos, conflitantes, não avaliados ou de baixa confiança nunca são interpretados como condição favorável.

Não armazenar uma classificação de risco como se fosse um fato bruto. “Existe um endpoint de autenticação” pode ser ContextFact; “a mudança representa risco de segurança R2” é uma avaliação.

### 3.5 ChangeAssessment — avaliação contextual da mudança

Registra julgamentos de risco, consequência e impacto associados a uma Change e a uma ScopeRevision.

Eixos independentes:

| Eixo | Semântica |
|---|---|
| Segurança | R0–R3, exclusivamente para risco de segurança, preservando a taxonomia existente. |
| Privacidade | Exposição ou consequência envolvendo dados pessoais/sensíveis. |
| Integridade | Consequência de corrupção, perda ou alteração indevida. |
| Disponibilidade | Consequência para continuidade e capacidade operacional. |
| Financeiro | Exposição e consequência econômica. |
| Compliance | Relevância legal, regulatória ou contratual. |
| Operacional | Consequência para processos, serviços e operadores. |

Dimensões de impacto técnico:

- componentes e superfícies afetadas;
- consumidores internos e externos;
- compatibilidade e quebra de contrato;
- dependências e acoplamento;
- reversibilidade, compensabilidade e custo de recuperação;
- alcance dos dados e ambientes afetados.

Toda dimensão deve admitir explicitamente não avaliada, desconhecida ou conflitante. Ausência de classificação não equivale a R0 nem a impacto inexistente.

### 3.6 PolicyInputSnapshot — fotografia dos fatos normativos

Representa o conjunto imutável de entradas normalizadas usado por uma avaliação de política.

Deve referenciar:

- ContextFacts aceitos e suas proveniências;
- ChangeAssessment aplicável;
- regime, ScopeRevision e targets;
- GovernanceProfiles e versões aplicáveis a cada target;
- conjunto resolvido de PolicySets/PolicyVersions e sua precedência;
- Claims verificadas que uma regra permita usar como entrada;
- versão do normalizador;
- instante de corte e referências aos objetos avaliados.

O snapshot permite reproduzir a avaliação. Uma atualização dos fatos ou do escopo gera novo snapshot; não altera retroativamente o que foi utilizado por uma PolicyEvaluation anterior.

Uma Claim só pode participar de uma entrada normativa se sua validade tiver sido estabelecida antes da avaliação e se a regra declarar explicitamente essa dependência. A política não pode consumir como fato o resultado que ela própria está calculando. Dependências entre avaliações precisam formar um grafo acíclico.

### 3.7 Claim — afirmação verificável

Representa uma proposição sobre a Change, o sistema ou o resultado esperado.

Atributos:

- `claim_id` e `change_id`;
- proposição específica;
- tipo de propriedade afirmada, quando útil (comportamento, compatibilidade, segurança, integridade, operação etc.);
- escopo/objeto ao qual se aplica;
- origem da afirmação e responsável;
- estado epistemológico.

Estados preservados do ADR-001:

- `unproven`
- `supported`
- `verified`
- `refuted`
- `obsolete`

“Hipótese”, “inferência” e “observação” não são estados substitutos. São qualificações sobre a base da afirmação ou a origem do conhecimento. Uma observação registrada é normalmente uma Evidence; uma Claim é a proposição que pode ser sustentada ou contestada.

A criticidade de uma Claim não deve, isoladamente, criar uma obrigação normativa. A política determina quais propriedades precisam ser demonstradas para avançar um gate.

### 3.8 Evidence — registro de evidência

Representa um artefato, execução, observação ou registro que sustenta, contesta ou qualifica uma Claim.

Atributos:

- identificador;
- origem e método: observação, análise, experimento, execução de teste, documentação ou revisão;
- Actor/ferramenta que produziu o registro;
- referência ao artefato bruto ou registro preservado;
- objeto e snapshot avaliados: commit, tree, arquivo, configuração, ambiente, dado ou comportamento;
- data, contexto e condições da coleta;
- limitações, cobertura e integridade;
- avaliação de confiabilidade com justificativa e critérios.

Não reduzir confiabilidade a uma nota ordinal sem explicar método e origem. “Foi produzido por ferramenta determinística” não demonstra, por si só, que a ferramenta avaliou a propriedade correta.

A aplicabilidade de uma Evidence é relativa à Claim, ao escopo e ao objeto avaliado. Não existe um `valid=true` universal que torne uma evidência apropriada para qualquer afirmação.

### 3.9 ClaimEvidenceLink — relação entre afirmação e evidência

Relaciona uma Claim a uma Evidence, indicando se ela:

- sustenta;
- contesta;
- qualifica;
- não é conclusiva para a afirmação.

A relação registra o escopo ao qual se aplica e a justificativa. Uma Evidence pode ser relevante para várias Claims, e uma Claim pode receber evidências favoráveis e contrárias.

### 3.10 Verification — processo de verificação

Avalia se um conjunto de evidências satisfaz os critérios de uma Claim.

Atributos:

- Claim avaliada;
- evidências e relações utilizadas;
- critérios e método;
- executor (humano, ferramenta ou sistema);
- objeto/snapshot e ambiente efetivamente avaliados;
- instante, resultado, limitações e dependências;
- estado do processo: pendente, concluído ou invalidado.

Resultados possíveis incluem satisfeito, insuficiente, falhou ou inconclusivo. Resultado e estado de validade são dimensões diferentes: uma verificação concluída pode estar obsoleta porque seu objeto mudou. A máquina de estado de conhecimento do ADR distingue `current`, `pending`, `refuted` e `obsolete`; cada entidade aplica esses estados conforme sua semântica. Verification registra o resultado em campo separado.

Uma Claim só pode ser `verified` quando existe Verification satisfatória, com evidências válidas e vinculadas ao escopo/objeto atual. A existência de Evidence, isoladamente, não promove Claim para verified.

### 3.11 PolicySet, PolicyVersion e PolicyRule

`PolicySet` agrupa regras aplicáveis a um contexto. `PolicyVersion` identifica uma versão imutável do conjunto. `PolicyRule` declara:

- escopo de aplicação;
- condição de ativação;
- regime/target relevante;
- obrigação ou controle resultante;
- critérios de aplicabilidade;
- elegibilidade a waiver;
- referência a invariantes não dispensáveis;
- precedência e compatibilidade com outras regras.

Os níveis podem incluir universal, organizacional, projeto, domínio e target. Regras mais específicas podem adicionar obrigações, mas não reduzir invariantes ou obrigações superiores. Conflito não resolvido resulta em BLOCKED, nunca em escolha discricionária do agente.

### 3.12 PolicyEvaluation — avaliação determinística

Aplica o conjunto efetivo de políticas sobre um PolicyInputSnapshot.

Contrato:

`Policy(normalized facts, resolved policy bundle version) -> obligations`

Em projetos multi-repositório ou multi-target, o bundle resolvido contém as PolicyVersions aplicáveis, sua precedência e os GovernanceProfiles de cada target. A resolução deve ser explícita e imutável; não pode depender de ordem implícita de leitura ou de escolha do agente.

A mesma entrada normalizada e o mesmo bundle resolvido devem produzir as mesmas obrigações. Para reprodutibilidade, a avaliação registra versão do motor, versão do normalizador, snapshot de entrada, identidade/digest do bundle e suas versões constituintes, resultado e justificativa estruturada.

Ausência, incompletude, conflito ou baixa confiança não podem ser convertidos em condição favorável, N/A ou waiver. O resultado deve bloquear, pedir investigação ou aplicar controles conservadores definidos por regra.

### 3.13 ApplicabilityDecision, ObligationInstance e EnforcementBinding

São conceitos distintos:

- **ApplicabilityDecision:** registra se um controle/rule se aplica, não se aplica por condição objetiva ou permanece indeterminado. Um N/A precisa referenciar o controle considerado e a condição objetiva que o torna inaplicável.
- **ObligationInstance:** instância de obrigação gerada para uma Change por uma PolicyEvaluation. Inclui origem normativa, versão da regra, escopo, critérios e elegibilidade a waiver.
- **EnforcementBinding:** descreve como o ambiente tenta aplicar a obrigação: bloqueio técnico, controle procedural ou mecanismo compensatório. É uma capacidade/implementação, não uma alteração da obrigação normativa.

“Advisory” não deve ser apresentado como obrigação obrigatória satisfeita. Recomendações consultivas ficam separadas de obrigações que condicionam um gate. Um controle compensatório exige owner, evidência, escopo e autoridade; uma simples declaração do agente não equivale a enforcement.

### 3.14 ObligationEvaluation e GateEvaluation

`ObligationEvaluation` registra o resultado de um controle individual. Para controles aplicáveis, referencia a ObligationInstance. Para N/A, referencia a regra/controle e a ApplicabilityDecision correspondente.

Os quatro estados normativos permanecem:

- `PASS`
- `BLOCKED`
- `WAIVED`
- `N/A`

`GateEvaluation` agrega as avaliações dos controles que condicionam uma transição (por exemplo, aceitação, integração ou release). Não é a mesma coisa que uma ObligationEvaluation.

Regra de agregação proposta:

1. qualquer controle BLOCKED mantém o gate BLOCKED;
2. sem bloqueios, a existência de controle WAIVED torna o gate WAIVED;
3. com todos os controles aplicáveis em PASS e ao menos um aplicável, o gate é PASS;
4. se nenhum controle se aplicar, o gate é N/A.

A regra precisa ser determinística. Gate não possui estado “stale”: quando uma dependência se torna inválida, a avaliação anterior é invalidada e o gate volta a BLOCKED até reavaliação.

### 3.15 NonWaivableInvariant — invariantes não dispensáveis

As seis invariantes universais do ADR-001 devem ser tratadas como uma classe normativa própria, não como controles que possam receber waiver:

1. integridade e ausência de destruição não autorizada;
2. rastreabilidade de toda mudança integrada;
3. segurança de dados e segredos;
4. veracidade das evidências;
5. limite de autoridade do agente;
6. invalidação de validações dependentes de estados alterados.

Nenhuma PolicyRule, ObligationInstance ou Waiver pode reduzir ou dispensar essas invariantes. Uma operação destrutiva explicitamente autorizada, dentro da autoridade e do escopo correspondentes, não é waiver da integridade.

### 3.16 Actor, RoleAssignment e AuthorityDecision

**Actor** representa uma pessoa, agente ou sistema automatizado. Identidade não carrega papéis permanentes como atributo implícito.

**RoleAssignment** atribui um papel a um Actor em um contexto e período definidos, com fonte de autoridade e escopo. Papéis centrais:

- autoria;
- revisão independente;
- aceitação;
- autorização de integração;
- autorização de release;
- concessão de waiver.

**AuthorityDecision** registra o ato efetivo: decisão, responsável, papel exercido, Change, ScopeRevision/snapshot, gate ou controle, justificativa, instante e resultado. Quando autoriza uma ação, também identifica a operação permitida, os targets, o escopo exato, o snapshot/hash do plano, o bundle de política considerado, as condições de uso e a validade da decisão.

Atribuição de papel não é aprovação. Uma pessoa pode ter autoridade para aceitar mudanças em um projeto e não ter autoridade para conceder waiver em outro.

Regras:

- revisão independente é humana e não pode ser executada por agente;
- quando exigida, o revisor não coincide com nenhum autor da Change;
- em ambiente solo, política local pode admitir autorrevisão estruturada para escopos de baixo risco; o registro deve identificá-la como autorrevisão, nunca como independente;
- mudanças de alto impacto ou alto risco não dispensam controles essenciais por ausência de terceiro. A política deve exigir evidência técnica rigorosa e, quando houver julgamento humano independente material, revisão externa ou outro mecanismo autorizado que realmente cubra essa propriedade; testes automatizados não substituem julgamento humano por presunção;
- agente não aprova a própria mudança, não concede waiver e não dispensa gates unilateralmente;
- autorização é separada da execução: um sistema automatizado pode executar uma integração já autorizada, sem se tornar a autoridade que a autorizou.

### 3.17 AuthorizationGrant — concessão de autorização

Representa a permissão concreta emitida por uma AuthorityDecision aprovada. É distinta da decisão histórica que a originou.

Atributos semânticos:

- identificador do grant e AuthorityDecision de origem;
- principal autorizado e operação/ação permitida;
- Change, ScopeRevision, targets e artefatos abrangidos;
- hash/digest do plano ou snapshot exato autorizado;
- bundle/versão de política considerado;
- validade, condições, limite de uso e estado;
- referência à execução que consumiu o grant, quando aplicável.

Estados do ciclo de autorização definidos no ADR: `active`, `expired`, `revoked`, `consumed`.

Uma autorização para criar Issues e Project items, por exemplo, não é autorização genérica para qualquer escrita no GitHub. Ela deve estar vinculada ao plano exato, às operações e aos targets autorizados. Alteração de plano/hash ou target exige nova decisão/grant.

Se a execução puder produzir efeitos parciais em vários sistemas, o consumo do grant deve ser ligado a um registro de execução ou evidência equivalente, com idempotência, resultado parcial e artefatos efetivamente criados. Não inferir execução bem-sucedida apenas porque o grant foi emitido.

### 3.18 Waiver — exceção formal

Registra uma exceção sobre uma obrigação dispensável.

Atributos:

- obrigação e controle abrangidos;
- autoridade que concedeu e AuthorityDecision correspondente;
- justificativa e risco residual;
- Change, ScopeRevision, target e snapshot abrangidos;
- data de início, validade e expiração;
- condições, limites e estado.

Estados preservados do ADR-001:

- `active`
- `expired`
- `revoked`
- `consumed`

`invalidated_by_change` não deve ser introduzido como estado adicional de waiver. Uma mudança relevante no escopo pode exigir revogação ou reavaliação conforme a regra de validade, registrada como evento. Nunca transforma o waiver em autorização para um escopo novo.

### 3.19 ArtifactReference — ligação com artefatos técnicos

Representa referência externa associada à Change.

Tipos possíveis incluem issue, branch, commit, tree, PR, arquivo, workflow run, relatório, build, pacote, release, deployment ou snapshot de ambiente.

Atributos:

- tipo e provedor;
- identificador externo e localização;
- digest/versão imutável, quando disponível;
- relação com a Change (origina, implementa, avalia, integra, publica);
- ScopeRevision coberta;
- condição de retenção e localização do registro preservado.

O estado de retenção de uma branch não é o estado da Change. Uma branch remota pode ser removida após integração sem apagar Change, decisões, evidências ou histórico. Para branch exploratória não integrada e trabalho local não commitado, a limpeza requer preservação ou autorização explícita correspondente.

### 3.20 GovernanceEvent — trilha de auditoria

Registro append-only de eventos relevantes para reconstrução histórica.

Atributos:

- identificador e tipo do evento;
- Actor;
- entidade e objeto afetados;
- instante do evento e instante de registro;
- referências a snapshots, decisões e artefatos;
- correlação/causalidade com eventos anteriores;
- payload estruturado, versionado e sem segredos desnecessários.

Eventos incluem criação de Change, revisão de escopo, validação de fato, avaliação de política, criação de obrigação, conclusão/invalidação de verificação, decisão de revisão/aceitação, waiver, autorização, integração e encerramento.

Um resumo textual isolado não é suficiente para reproduzir uma decisão normativa.

## 4. Relações e cardinalidades

As cardinalidades são condicionais ao regime e ao estado. Não se deve impor gates de delivery a toda Change exploratória.

| Relação | Cardinalidade | Condição/semântica |
|---|---:|---|
| Change → ScopeRevision | 1 : 1..N | Toda Change possui uma primeira revisão; revisões posteriores são imutáveis. |
| Change → ChangeWorkUnit | 1 : 0..N | Decomposição opcional; WorkUnits continuam sob a governança da Change. |
| Change → ChangeRelation → Change | 1 : N por papel de origem/destino | Relações direcionais entre Changes independentes; `derived_from` é linhagem específica. |
| Change → Targets | 1 : 1..N | Um resultado coerente pode abranger vários targets. |
| Target → GovernanceProfile | 1 : 0..N | Perfis versionados podem diferir entre repositórios/ambientes. |
| Change exploratória → Change delivery derivada | 1 : 0..N | Uma investigação pode originar várias entregas. |
| Change → ContextFact | 1 : 0..N | Fatos podem estar ausentes, incompletos ou em disputa. |
| Change → ChangeAssessment | 1 : 0..N | Avaliações versionadas por revisão/contexto. |
| Change → Claim | 1 : 0..N | Afirmações independentes. |
| Claim ↔ Evidence | N : N | Relação explícita por ClaimEvidenceLink. |
| Claim → Verification | 1 : 0..N | Reavaliações podem ocorrer após invalidação. |
| Verification → Evidence | 1 : 0..N | Verificação concluída como satisfeita exige evidência suficiente. |
| Change → PolicyEvaluation | 1 : 0..N | Cada execução referencia snapshot e versão de política. |
| PolicyEvaluation → ObligationInstance | 1 : 0..N | Apenas controles aplicáveis geram obrigações. |
| PolicyEvaluation → ApplicabilityDecision | 1 : 0..N | Registra aplicabilidade, N/A ou indeterminação. |
| ObligationInstance → ObligationEvaluation | 1 : 1..N | Reavaliações não apagam resultados históricos. |
| GateEvaluation → ObligationEvaluation | 1 : 1..N | Gate agrega avaliações de controles. |
| ObligationInstance → Waiver | 1 : 0..N | Histórico de exceções; no máximo uma waiver ativa concorrente para o mesmo escopo/obrigação. |
| Actor → RoleAssignment | 1 : 0..N | Papéis dependem de contexto, escopo e período. |
| Change → AuthorityDecision | 1 : 0..N | Decisões são registros de atos, não simples atribuições. |
| AuthorityDecision → AuthorizationGrant | 1 : 0..N | Um grant aprovado materializa uma permissão delimitada e verificável. |
| Change → ArtifactReference | 1 : 0..N | Uma Change pode abranger múltiplos artefatos. |
| Change → GovernanceEvent | 1 : 0..N | Eventos preservam a evolução da governança. |

## 5. Máquinas de estado independentes

As quatro máquinas do ADR permanecem separadas:

| Máquina | Objeto | Responsabilidade |
|---|---|---|
| Ciclo de vida | Change | Evolução do trabalho: investigação, planejamento, implementação, verificação, aceitação, integração, release ou encerramento. |
| Gate | GateEvaluation / ObligationEvaluation | Resultado dos controles: PASS, BLOCKED, WAIVED ou N/A. |
| Conhecimento | Claim / Evidence / Verification | Validade da afirmação, atualidade da evidência e estado da verificação. |
| Autoridade | RoleAssignment / AuthorityDecision / AuthorizationGrant / Waiver | Papéis, decisões, grants ativos e validade/consumo de autorizações e exceções. |

Uma transição em uma máquina não implica automaticamente transição equivalente nas demais. Por exemplo, uma Change pode estar implementada com gate BLOCKED; uma verificação pode estar concluída e obsoleta; uma autorização pode expirar sem alterar o histórico da Change.

## 6. Invalidação e dependências

A validade deve depender do objeto e das condições efetivamente avaliadas, não apenas de timestamp.

Cada Verification, GateEvaluation e AuthorityDecision registra suas dependências relevantes:

- Change e ScopeRevision;
- commit/tree/digest, arquivo, configuração, ambiente ou comportamento avaliado;
- PolicyInputSnapshot e versão de política;
- critérios de verificação;
- Claims e evidências utilizadas;
- target e conjunto integrado, quando aplicável.

Uma mudança material cria uma nova ScopeRevision ou um novo snapshot de objeto. O mecanismo de invalidação percorre as dependências e identifica quais resultados precisam ser reavaliados.

Regras:

1. evidência de escopo comprovadamente não afetado pode continuar válida, desde que sua referência e isolamento sejam demonstráveis;
2. verificação ligada ao objeto alterado fica invalidada;
3. revisão, aceitação ou autorização sobre o diff/conjunto integrado alterado precisa de reavaliação;
4. resultados inválidos não podem continuar produzindo PASS;
5. o gate dependente fica BLOCKED até nova avaliação;
6. o histórico anterior é preservado, nunca reescrito como se a aprovação não tivesse existido.

## 7. Invariantes estruturais do modelo

1. **Sem autoaprovação por agente:** agente não exerce autoridade de revisão independente, aceitação da própria mudança ou concessão de waiver. Uma automação pode executar uma ação autorizada por autoridade válida, mas não emitir a autorização.
2. **Revisão independente:** quando exigida, o revisor é humano e distinto de todos os autores da Change.
3. **Snapshot obrigatório:** PASS e Verification satisfatória referenciam objeto e contexto exatos; mudança relevante invalida dependências.
4. **Waiver limitado:** waiver só pode se referir a controle dispensável, com autoridade, justificativa, escopo, prazo e auditoria. Invariantes universais nunca são dispensáveis.
5. **N/A objetivo:** N/A exige regra/controle identificado, condição contextual verificável e justificativa. Ausência de evidência ou falta de informação não é N/A.
6. **Fato não presumido:** fato incompleto, conflitante, proposto por agente ou não validado não reduz rigor normativo.
7. **Preservação:** fechamento sem integração não autoriza descarte automático de artefatos, evidências, Claims ou eventos.
8. **Determinismo:** mesmo PolicyInputSnapshot e mesmo conjunto de versões de políticas produzem as mesmas obrigações.
9. **Hierarquia:** regra específica pode adicionar obrigações, mas não enfraquecer invariantes ou obrigações superiores.
10. **Enforcement honesto:** skill, prompt ou documentação não são apresentados como bloqueio técnico. Capacidade ausente/falha exige compensação verificável ou bloqueio explícito.
11. **Autorização vinculada:** um AuthorizationGrant é limitado a principal, ação, targets, plano/snapshot e validade exatos. Alteração material requer nova autorização.
12. **Coordenação multi-target:** WorkUnits podem decompor uma Change, mas não criam aceitação independente implicitamente. Fronteiras de governança independentes exigem Changes distintas e relações explícitas.

## 8. Cenários de validação do modelo

Os cenários abaixo são testes de domínio propostos, não evidência de que o modelo já tenha sido validado em projetos reais.

| Cenário | Resultado esperado |
|---|---|
| Alteração apenas editorial em documentação compartilhada | Change delivery quando entrar no repositório compartilhado; controles de código podem ser N/A por condição objetiva; integridade, rastreabilidade e revisão do conteúdo continuam aplicáveis. |
| Spike descartável em sandbox | Change exploratory; evidências e decisões preservadas; encerramento sem integração permitido; promoção cria nova Change delivery. |
| Mudança em prompt/skill que altera comportamento ou ferramentas disponíveis a agentes | Avaliar impacto no comportamento e autoridade do agente; prompt não concede permissão, mas mudança de instrução pode ter consequências operacionais e de segurança. |
| Alteração em autenticação, autorização, segredos ou fronteira de confiança | Avaliação explícita de segurança e outros eixos; obrigações correspondentes não podem ser reduzidas por tamanho do diff. |
| Diff muda depois de revisão e aceitação | Invalidar somente verificações/decisões dependentes do escopo alterado; reavaliar gates correspondentes antes de integração. |
| CI ou proteção de branch indisponível | Registrar capacidade ausente; exigir compensação verificável e autorizada ou BLOCKED. Não declarar enforcement técnico inexistente. |
| Branch exploratória não integrada é removida | Exigir preservação ou autorização explícita; manter Change, Claims, evidências e eventos. |
| Vários commits e PRs compõem uma entrega | Manter uma Change, com várias ArtifactReferences e snapshots; PR não substitui identidade da Change. |
| Política de projeto conflita com política universal | Não reduzir obrigação universal; conflito não resolvido resulta em BLOCKED. |
| Agente propõe que uma alteração é de baixo risco sem evidência | Proposta não entra como fato normativo validado; pedir validação ou adotar controle conservador. |

A validação D9 deve observar se esses cenários produzem decisões proporcionais, N/A correto, incerteza explícita, respeito a autoridade, preservação histórica e invalidação adequada.

## 9. Decisões ainda abertas antes de um schema físico

Este modelo não fecha prematuramente:

1. formato canônico de ContextFact e critérios de confiança/proveniência;
2. taxonomias e escalas para eixos de privacidade, integridade, disponibilidade, financeiro, compliance e operação;
3. composição e precedência formal entre políticas;
4. grafo de dependências e granularidade mínima de invalidação;
5. critérios que distinguem autorrevisão aceitável, revisão independente e verificação automatizada;
6. política de retenção para snapshots, evidências e referências a artefatos;
7. representação física de eventos, projeções e estados calculados.

Essas decisões devem ser resolvidas com cenários e requisitos de consumidores, não pela escolha antecipada de banco, YAML ou framework.

## Falha de tentativa e thread de recuperação

Uma falha pertence à tentativa de execução que a produziu e deve permanecer registrada como fato histórico. O ALDC não deve substituir o resultado de uma tentativa falha pelo resultado de uma tentativa posterior.

A recuperação abre uma nova thread de trabalho vinculada à tentativa falha e à mesma Change. Essa thread deve explicar o motivo conhecido da falha, indicar o escopo afetado e preservar as evidências que fundamentam o diagnóstico. Uma nova tentativa é executada a partir dessa thread, mantendo a cadeia de rastreabilidade.

A falha de uma tentativa não implica, por si só, que a Change esteja terminalmente falha. A Change continua aberta enquanto houver correção ou trabalho exigido. O estado consolidado da Change deve representar se o trabalho continua executável, está bloqueado ou aguarda ação; o histórico de tentativas registra as falhas ocorridas. Não existe encerramento parcial da Change.

A política de repetição deve permitir novas tentativas automáticas de recuperação, mas sempre com limite configurável por contexto e tipo de operação. Atingido esse limite, novas tentativas automáticas são suspensas e uma decisão humana é solicitada. Uma vez autorizada a continuação, o humano pode determinar quantas novas tentativas forem necessárias, sem teto numérico imposto pelo ALDC; cada tentativa permanece sujeita às políticas aplicáveis e ao registro de auditoria. Esse limite não se confunde com as tentativas de verificação de condições externas, que possuem política própria. Nenhuma repetição apaga ou substitui o registro de uma tentativa falha.


## 10. Limites de implementação e integração com ALDC

Este documento é um modelo conceitual de domínio, não um schema físico, ORM ou prova de runtime implementado. A arquitetura-alvo do ALDC é a de um produto integrado descrita nos ADRs. O Core do produto aplica as invariantes e políticas; adapters conectam repositórios, ferramentas, frameworks, runtimes, CI/CD e ambientes externos.

O modelo de Change existente continua sendo a base de governança. Seu refinamento deve incorporar os objetos necessários ao ciclo de vida unificado, sem criar uma segunda entidade concorrente de Change. Entre as lacunas a modelar estão projeto, software, agente, identidade referenciada pelo NAF, implementação, composição comportamental, dependências, versões, deploy e eventual atuação pós-deploy.

Uma Change pode abranger múltiplos targets e repositórios e conter várias WorkUnits, commits, PRs, execuções e tentativas. Resultados parciais devem ser visíveis, mas não constituem encerramento parcial. A relação entre o estado consolidado da Change e as tentativas de execução deve evitar máquinas de estado redundantes ou contraditórias.

O ALDC pode atuar após o deploy quando isso estiver habilitado para o agente/projeto. A observabilidade operacional permanece no framework ou plataforma escolhida; o ALDC consulta essa camada por integração, sem exigir LangSmith. A ausência de LangSmith não pode impedir a governança central.

A especificação permanece `proposed` até revisão e validação dos cenários. A aprovação do modelo deve anteceder schemas físicos e automações normativas.
