# Skills operacionais do SLDC

As skills abaixo são procedimentos versionados para tarefas repetíveis. Elas não são agentes autônomos, não concedem permissões por si mesmas e não substituem os gates do workflow.

## Ordem de composição

| Etapa | Skill | Saída principal |
|---|---|---|
| G0 | `sldc-orchestrator` | Estado do workflow e handoffs |
| G1 | `sldc-intake` | Work item com problema e aceitação |
| G2 | `sldc-domain-architecture` | Mapa de domínio, plano e ADR quando necessário |
| G3 | `sldc-test-first` | Plano e testes que falham antes da implementação |
| G4 | `sldc-implementation` | Mudança pequena, diff e validação local |
| G5/G6 | `sldc-review-quality` | Achados priorizados e decisão de revisão |
| G5 | `sldc-security-review` | Threat model e achados de segurança |
| G7/G8 | `sldc-release-operations` | Checklist de release e plano de observação |

## Regras de uso

- Carregue somente a skill necessária para a tarefa atual.
- O conteúdo de uma skill não concede permissões ao agente; o runtime e o sistema operacional fazem isso.
- Não execute o workflow inteiro para uma alteração trivial de baixo risco.
- Skills de análise devem preferir leitura e relatório. Skills que escrevem código só atuam em workspace autorizado.
- Um humano decide escopo, arquitetura de alto impacto, aceitação de risco, merge e produção.
- Registre um handoff compacto entre etapas; não copie a conversa inteira.
