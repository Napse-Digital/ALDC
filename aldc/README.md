# ALDC — Agent Lifecycle Development & Control

**Estado:** arquitetura inicial proposta. Este diretório descreve o ciclo de vida dos agentes; não contém ainda um runtime executável.

## Relação com SLDC

- **SLDC:** engenharia do software que hospeda, integra e entrega o agente.
- **ALDC:** engenharia e governança do agente como unidade operacional: identidade, missão, contexto, ferramentas, políticas, avaliação, publicação, operação e aposentadoria.

ALDC é consumidor dos contratos universais Napse, standards, prompts e skills. Ele não substitui o SLDC: qualquer mudança de código/runtime continua sujeita aos gates do SLDC.

## Ciclo de vida de um agente

| Fase | Pergunta | Artefato/evidência |
|---|---|---|
| A0 — Intake | Que resultado o agente deve produzir e por quê? | Agent brief, owner, métricas e não-objetivos |
| A1 — Design | Qual missão, autonomia, identidade e fronteiras? | Agent spec, threat model, trust boundaries |
| A2 — Capability design | Quais ferramentas, dados, memória e integrações? | Capability manifest, schemas e permissões |
| A3 — Prompt/skill design | Quais instruções e procedimentos versionados? | Prompt versions, skills e fontes normativas |
| A4 — Evaluation | Como provar qualidade, segurança e limites? | Eval suite, adversarial tests, thresholds |
| A5 — Build & integration | Como implementar e integrar ao runtime? | Código, adapters, testes e SBOM conforme aplicável |
| A6 — Release | Qual versão, configuração, rollout e rollback? | Release manifest, approvals e provenance |
| A7 — Runtime | Como observar, limitar, interromper e recuperar? | Audit events, metrics, alerts, incident runbook |
| A8 — Change/retirement | Como evoluir, revogar e remover? | Change record, migration, revocation e archive |

## Contratos mínimos para cada agente

Cada agente precisa de um manifesto versionado que declare:
- agent ID, versão, owner e estado;
- missão, escopo e tarefas proibidas;
- identidade e modelo de autorização;
- ferramentas/capacidades com schemas, scopes e efeitos colaterais;
- fontes de contexto e classificação de confiança;
- memória: origem, retenção, atualização e política de exclusão;
- prompts/skills e versões;
- modelo(s), fallback e limites de custo/latência;
- avaliação, critérios de bloqueio e riscos conhecidos;
- limites de autonomia, aprovações humanas e ações proibidas;
- observabilidade, auditoria, suspensão e rollback.

## Princípios de execução

1. Prompt não é controle de acesso.
2. O runtime valida identidade, schema, autorização, quota e aprovação.
3. Cada ferramenta aplica autorização no serviço que executa o efeito.
4. Conteúdo externo, retrieval e tool output são dados não confiáveis.
5. Agentes não recebem credenciais de produção por padrão.
6. Ações irreversíveis, privilegiadas ou materiais exigem approval gate.
7. Estado, timeout, retry, idempotência, cancelamento e retomada são explícitos.
8. Agente pode ser suspenso, revogado ou aposentado sem apagar trilha de auditoria.
9. Avaliações incluem qualidade da tarefa, robustez, segurança, custo e comportamento fora de escopo.
10. Mudança de prompt, skill, modelo, ferramenta ou política pode alterar comportamento e deve ser versionada e avaliada.

## Integração com o repositório

- Contratos: `governance/napse/`
- Padrões de agentes: `standards/system-design/agent-systems/`
- Prompts: `prompts/`
- Skills: `skills/`
- Manifesto e template: `templates/agent-manifest.yaml`
- Avaliação: `templates/agent-evaluation.md`
- Workflow geral: `docs/workflow.md`
- Segurança: `docs/agent-security.md` e `docs/security-lifecycle.md`

O ALDC só se torna executável quando um runtime implementa esses contratos e produz evidências correspondentes.


## Prompts por etapa

Os prompts executáveis como instruções versionadas estão catalogados em [prompts/README.md](../prompts/README.md). Use [orquestrador ALDC](../prompts/aldc/00-orchestrator.md) para percorrer o ciclo; os prompts A0–A8 correspondem às fases da tabela acima. Cada fase possui contrato de entrada/saída e gate. Todos permanecem em estado proposed até revisão e avaliação. O runtime ainda precisa implementar os controles descritos.
