# ALDC — Agent Lifecycle Development & Control

**Estado:** especificação de domínio e ciclo de vida em definição. Define fases, artefatos, estados e critérios de gate; não afirma que o runtime ou enforcement já estejam implementados. Arquitetura fundacional: [ADR-0001](../docs/adr/0001-library-versus-runtime.md) e [ADR-0002](../docs/adr/0002-integrated-aldc-product.md).

## 1. Papel e fronteiras

O ALDC governa o ciclo de vida do agente e do software que o implementa. A identidade lógica do agente é distinta de sua implementação: trocar modelo, provedor, framework ou ferramentas não cria automaticamente outro agente. A identidade será administrada em integração com o NAF. O ALDC acompanha missão, autonomia, contexto, memória, ferramentas, instruções, avaliação, release, deploy, suspensão e aposentadoria.

- **SLDC:** governa o software, infraestrutura e runtime que hospedam, integram e entregam agentes.
- **ALDC:** governa a identidade referenciada, definição, composição comportamental, capacidades e ciclo de vida de agentes, em coordenação com o software que os implementa.
- **Governança Napse:** fornece um conjunto de contratos organizacionais para sistemas Napse, aplicável somente quando aprovado e adotado no escopo.
- **Projeto consumidor:** declara seu próprio perfil de governança. Um projeto externo pode adotar ALDC sem herdar políticas Napse.

Mudanças no código/runtime continuam sujeitas ao SLDC. Aprovação de um gate ALDC não substitui revisão de código, segurança, infraestrutura ou release exigidas pelo SLDC.

## 2. Unidade de ciclo e artefatos

O ALDC separa três objetos:

1. **Agent definition:** identidade lógica, missão, limites, capacidades e configuração desejada.
2. **Agent version/release:** referência versionada à combinação de implementação e componentes que determinam comportamento — código, instruções, configuração, modelo, ferramentas, permissões, conexões, contexto e dependências. A reconstrução do que foi avaliado/aprovado deve ser possível; imutabilidade universal de toda composição não é presumida.
3. **Lifecycle record:** registro append-only das decisões, estados de gate, evidências, aprovações, exceções e transições de uma versão.

O manifesto de definição usa [templates/agent-manifest.yaml](../templates/agent-manifest.yaml). O registro operacional usa [templates/agent-lifecycle-record.yaml](../templates/agent-lifecycle-record.yaml). Um arquivo não substitui o outro: manifesto descreve; registro demonstra o processo de mudança e aprovação.

Cada versão MUST referenciar a identidade do agente e as versões ou referências dos componentes comportamentais relevantes. Alterações de componentes devem ser visíveis mesmo quando o código principal não muda. A gestão da identidade é integrada ao NAF; o contrato entre NAF e ALDC ainda será especificado.

## 3. Fases e gates A0–A8

| Fase | Objetivo | Saída obrigatória | Critério mínimo de saída |
|---|---|---|---|
| A0 — Intake | Confirmar problema, owner, valor e adequação de agente | Agent brief, alternativas, missão, métricas e não-objetivos | Owner responsável, missão delimitada e justificativa para agente |
| A1 — Design | Definir identidade, autonomia, fronteiras e falhas | Agent spec, matriz de autonomia, trust boundaries, threat model proporcional | Cada classe de ação tem autoridade e controle identificáveis |
| A2 — Capabilities/context | Definir ferramentas, dados, integrações e memória | Capability inventory, schemas, permissões, proveniência e políticas de memória | Toda capacidade tem owner, finalidade, scope e enforcement esperado |
| A3 — Prompts/skills | Especificar instruções versionadas e comportamento esperado | Inventário/versionamento, output schemas, stop conditions e exemplos | Instruções rastreáveis, testáveis e sem autoridade própria |
| A4 — Evaluation | Definir e executar avaliação de qualidade, segurança e robustez | Eval plan, dataset/version, thresholds, resultados e limitações | Thresholds definidos antes da execução; falha crítica bloqueia |
| A5 — Build/integration | Implementar integração no runtime autorizado | Código/adapters, manifest implementado, testes e evidências de runtime | Controles aprovados são aplicados no runtime e nos serviços de efeito |
| A6 — Release | Preparar release identificável e reversível | Release manifest, provenance, approvals, rollout e rollback plan | Prontidão evidenciada; ativação permanece separada |
| A7 — Pós-deploy (quando habilitado) | Integrar-se à operação/observabilidade escolhida e executar ações de ciclo de vida autorizadas | Referências de observabilidade, eventos relevantes e decisões autorizadas | Escopo pós-deploy explicitamente habilitado; integração e autoridade disponíveis |
| A8 — Change/retirement | Controlar novas mudanças, suspensão, reativação, revogação e aposentadoria | Change record, reavaliação aplicável, decisões de autorização e evidências de encerramento | Nova versão avaliada ou aposentadoria verificada, sem permissões órfãs |

Os prompts A0–A8 correspondentes estão em [prompts/README.md](../prompts/README.md). Eles permanecem `proposed` até revisão e avaliação comportamental. O prompt organiza o trabalho; a skill referenciada executa procedimentos; contratos definem requisitos; runtime e serviços aplicam controles.

### Pontos de controle de avaliação

A4 começa antes da implementação: define dataset, dimensões, assertions, thresholds e falhas críticas. Depois de A5, a mesma suite ou uma versão compatível deve ser executada contra a integração real. A prontidão A6 depende dos resultados pós-integração; um plano de avaliação sem resultados não qualifica um release.

Mudanças materiais após avaliação invalidam a evidência afetada. A alteração pode exigir repetição total ou parcial, desde que a análise de impacto justifique a seleção e registre o que não foi reexecutado.

## 4. Estados do ciclo de vida

O estado do agente/release é distinto do estado de cada gate.

| Estado | Significado |
|---|---|
| `proposed` | Intake iniciado; nenhuma capacidade operacional concedida |
| `designed` | Missão, owner, identidade, autonomia e fronteiras especificados |
| `specified` | Manifesto, capacidades, contexto e instruções definidos |
| `implemented` | Integração construída; capacidades ainda dependem de aprovação/ativação |
| `qualified` | Avaliação pós-integração passou nos thresholds aplicáveis |
| `release_ready` | Release e rollout preparados, aprovados para ativação |
| `active` | Release ativado por autoridade explícita |
| `suspended` | Execução ou capacidades interrompidas por decisão operacional |
| `retiring` | Revogação, migração e descarte em andamento |
| `retired` | Execução encerrada; credenciais e triggers revogados; dados/evidências tratados |
| `rejected` | Proposta encerrada sem autorização para implementação/ativação |

Transições permitidas:

- `proposed → designed → specified → implemented → qualified → release_ready → active`
- `active → suspended → active`, somente após remediação, reavaliação necessária e aprovação de reativação.
- `active → retiring → retired` ou `suspended → retiring → retired`.
- `proposed`, `designed` ou `specified` podem terminar em `rejected`.
- Mudança material de comportamento cria nova versão iniciada em `proposed`; não modifica release ativo de forma silenciosa.

Uma emergência pode suspender um agente sem aguardar a conclusão de A8. Suspensão interrompe a operação, mas preserva identidade e histórico. A reativação exige nova autorização. Exclusão/aposentadoria é distinta de suspensão e deve preservar evidências necessárias. O ALDC não precisa acompanhar continuamente todo agente após o deploy: a atuação pós-deploy é opcional por projeto/agente, e a operação nativa pertence ao framework/plataforma escolhida.

## 5. Estados de gate e regra de evidência

Cada fase do registro usa um dos estados:

- `PASS`: critério satisfeito com evidência verificável vinculada à versão.
- `BLOCKED`: falta requisito, falhou controle ou não existe autoridade; impede transição.
- `WAIVED`: exceção explícita, escopada, justificada, com responsável, validade e controle compensatório. Não pode dispensar identidade/autorização no ponto de efeito ou capacidade de suspensão de agente ativo.
- `N/A`: fase/controle não aplicável, com motivo verificável.

`not_started` e `in_progress` são estados de execução, não decisões de gate. Não converter ausência de evidência em `PASS`. Uma exceção expirada volta a bloquear.

Toda aprovação MUST apontar para o artefato e a versão exatos, autoridade, escopo, decisão, data, validade/condições e referência persistente. Aprovação de código, merge de PR ou concordância textual genérica não substituem aprovação de risco ou de ativação quando estas forem exigidas.

## 6. Contratos e perfil de governança

O orquestrador deve resolver o perfil de governança antes de avaliar gates:

1. Identificar organização, produto, tenant/ambiente e owner responsável.
2. Listar contratos e standards aplicáveis, com versão e escopo.
3. Tratar somente contratos `approved` e aplicáveis como requisitos normativos.
4. Registrar `draft`/`proposed` como pendências ou propostas, nunca como política vigente.
5. Se a autoridade ou aplicabilidade estiver ambígua, bloquear a decisão afetada ou solicitar definição humana.

Para Napse, consulte [governance/napse](../governance/napse/README.md). Para consumidor externo, ALDC não importa esse catálogo implicitamente: o projeto seleciona sua política própria e registra lacunas.

## 7. Gates humanos e autoridade

A automação pode coletar evidência, recomendar decisões e preparar artefatos. Ela não pode se autoconceder autoridade. No mínimo, devem existir autoridades identificadas para:

- aceitar missão e owner (A0);
- aceitar autonomia e fronteiras de risco (A1);
- aprovar capacidades e scopes (A2);
- aceitar thresholds e exceções de avaliação (A4);
- aprovar release e ativação (A6);
- suspender, reativar e aposentar (A7/A8).

Uma pessoa pode acumular papéis somente se isso for permitido pelo perfil de risco e declarado no registro. O prompt não pode ocupar o papel de aprovador.

## 8. Limite de enforcement

O runtime consumidor MUST aplicar, fora do modelo:
- autenticação e identidade de workload;
- autorização por ação/recurso/tenant;
- schema validation e limites de execução;
- quotas, timeout, retry e idempotência;
- aprovação humana antes de efeitos protegidos;
- trilha de auditoria e redaction;
- suspensão, revogação e controle de versão.

Cada ferramenta também revalida autorização no serviço que executa o efeito. A ausência desses controles bloqueia a capacidade correspondente; um texto dizendo “não faça” não substitui uma negação técnica.

## 9. Critério de prontidão

Um agente está pronto para ativação apenas quando:
1. manifesto e lifecycle record identificam a mesma versão e configuração;
2. contratos aplicáveis foram resolvidos e seus estados são conhecidos;
3. cada capacidade habilitada tem owner, purpose, schema, scope e enforcement evidenciado;
4. avaliação integrada passou pelos thresholds previamente definidos e não há falha crítica aberta;
5. quando houver atuação pós-deploy, a integração de observabilidade, contenção e autoridade correspondente estão disponíveis; quando não houver, a operação fica sob responsabilidade da plataforma escolhida;
6. owners e autoridades de aprovação estão identificados;
7. release e ativação foram aprovados separadamente.

Isso é critério de prontidão definido pelo processo; não certifica segurança, conformidade legal ou qualidade absoluta.

## 10. Arquitetura do orquestrador ALDC\n\nO próprio ALDC usa o ecossistema LangChain: Deep Agents é o harness; LangGraph é o runtime e motor de workflow; LangChain fornece abstrações para modelos, ferramentas e middleware. LangSmith é opcional para tracing, observabilidade, avaliação e monitoramento. O Core do ALDC continua sendo a autoridade para domínio, políticas, autorizações, estados e evidências.\n\nEssa escolha não restringe os projetos gerenciados. Eles podem usar outros frameworks, linguagens, provedores, bancos, ferramentas e infraestruturas, desde que existam adapters com capacidades compatíveis.\n\nO ALDC tem responsabilidade central até o deploy e pode continuar atuando em produção quando explicitamente configurado. Não é um monitor universal obrigatório.\n\n## 11. Maturidade declarada

Esta versão transforma o ciclo inicial em uma especificação de fases, artefatos, estados, transições e gates. Ainda não significa que:
- exista runtime ALDC ou policy engine nesta biblioteca;
- prompts A0–A8 tenham passado por evals e recebido aprovação;
- contratos Napse desta revisão estejam aprovados;
- qualquer runtime consumidor esteja comprovadamente conforme.

O avanço de maturidade deve ocorrer por validação de contratos, testes de prompts, adapters/runtime e evidências reais por ambiente — não pela mudança de rótulo do documento.
