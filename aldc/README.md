# ALDC — Agent Lifecycle Development & Control

**Estado:** especificação do ciclo de vida v1.0.0, proposta para revisão. Define fases, artefatos, estados e critérios de gate; **não é um runtime executável nem prova de enforcement**.

## 1. Papel e fronteiras

O ALDC governa o agente como unidade operacional versionada: missão, identidade, autonomia, contexto, memória, ferramentas, instruções, avaliação, release, operação, suspensão, mudança e aposentadoria.

- **SLDC:** governa o software, infraestrutura e runtime que hospedam, integram e entregam agentes.
- **ALDC:** governa a definição, comportamento, capacidade e ciclo de vida de cada agente.
- **Governança Napse:** fornece um conjunto de contratos organizacionais para sistemas Napse, aplicável somente quando aprovado e adotado no escopo.
- **Projeto consumidor:** declara seu próprio perfil de governança. Um projeto externo pode adotar ALDC sem herdar políticas Napse.

Mudanças no código/runtime continuam sujeitas ao SLDC. Aprovação de um gate ALDC não substitui revisão de código, segurança, infraestrutura ou release exigidas pelo SLDC.

## 2. Unidade de ciclo e artefatos

O ALDC separa três objetos:

1. **Agent definition:** identidade lógica, missão, limites, capacidades e configuração desejada.
2. **Agent release:** versão imutável da combinação de código/configuração, modelo, prompts, skills, ferramentas, contexto, memória e políticas que define comportamento.
3. **Lifecycle record:** registro append-only das decisões, estados de gate, evidências, aprovações, exceções e transições de uma versão.

O manifesto de definição usa [templates/agent-manifest.yaml](../templates/agent-manifest.yaml). O registro operacional usa [templates/agent-lifecycle-record.yaml](../templates/agent-lifecycle-record.yaml). Um arquivo não substitui o outro: manifesto descreve; registro demonstra o processo de mudança e aprovação.

Cada release MUST poder ser associado ao `agent_id`, versão, commit/configuração e conjunto de referências comportamentais. Não se deve sobrescrever evidência de uma versão anterior.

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
| A7 — Runtime operations | Observar, conter e recuperar | Audit events, métricas, alertas, runbooks e incident records | Owner, observabilidade e mecanismo testado de suspensão disponíveis |
| A8 — Change/retirement | Controlar mudança, suspensão, revogação e aposentadoria | Change record, re-eval, migration, revocation e archive evidence | Nova versão avaliada ou aposentadoria verificada sem permissões órfãs |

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

Uma emergência pode suspender um release sem aguardar a conclusão de A8. A retomada é uma nova decisão controlada; rollback não é sinônimo de autorização automática para reativar.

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
5. observabilidade, contenção, fallback e rollback são operáveis;
6. owners e autoridades de aprovação estão identificados;
7. release e ativação foram aprovados separadamente.

Isso é critério de prontidão definido pelo processo; não certifica segurança, conformidade legal ou qualidade absoluta.

## 10. Maturidade declarada

Esta versão transforma o ciclo inicial em uma especificação de fases, artefatos, estados, transições e gates. Ainda não significa que:
- exista runtime ALDC ou policy engine nesta biblioteca;
- prompts A0–A8 tenham passado por evals e recebido aprovação;
- contratos Napse desta revisão estejam aprovados;
- qualquer runtime consumidor esteja comprovadamente conforme.

O avanço de maturidade deve ocorrer por validação de contratos, testes de prompts, adapters/runtime e evidências reais por ambiente — não pela mudança de rótulo do documento.
