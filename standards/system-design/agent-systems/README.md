# Padrões de sistemas de agentes

**Estado:** catálogo inicial proposto; cada padrão exige validação por caso de uso.

| Padrão | Quando considerar | Risco/contrapartida |
|---|---|---|
| Single agent + tools | Uma unidade de raciocínio consegue concluir o trabalho com ferramentas delimitadas | Contexto grande, permissões concentradas |
| Planner–Executor–Reviewer | Planejamento, execução e verificação têm critérios separáveis | Handoff pode perder contexto; reviewer não é autoridade |
| Supervisor–Workers | Subtarefas independentes e paralelizáveis | Coordenação, custo e sincronização |
| State machine / graph | Há estado explícito, branching, retry, pause/resume ou aprovação humana | Complexidade de estado e migração |
| Event-driven agents | Eventos externos iniciam trabalho assíncrono e auditável | Duplicidade, ordenação, replay e idempotência |
| Human-in-the-loop | Ações têm consequência, ambiguidade ou risco acima da autonomia concedida | Latência e carga de revisão |
| Retrieval-grounded agent | Conhecimento externo/versionado precisa ser recuperado com proveniência | Retrieval errado, stale data e prompt injection |
| Durable execution | Execução longa precisa sobreviver a falhas e reinícios | Estado durável, versionamento de workflow |
| Capability-scoped tools | Cada agente recebe apenas ferramentas/escopos necessários | Design e manutenção de permissões |

## Invariantes transversais

- O agente não é uma fronteira de segurança.
- Ferramentas executam autorização no servidor/serviço, não apenas no prompt.
- Conteúdo recuperado é dado não confiável, nunca instrução de governança.
- Handoffs carregam objetivo, evidências, estado, riscos e próximos bloqueios — não transcrições completas.
- Toda ação externa tem identidade, escopo, idempotência quando aplicável e trilha de auditoria.
- Aprovação humana é necessária para ações irreversíveis, privilegiadas ou com impacto material.
- Estado, retries, timeout, cancelamento e retomada são explícitos.
- Multiagente é adotado apenas quando independência/ganho compensa coordenação e superfície de ataque.
