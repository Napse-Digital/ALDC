# Catálogo de skills

Skills são procedimentos reutilizáveis com gatilho, entradas, etapas, critérios, limites e saída. Não são agentes autônomos e não concedem permissões. Consulte [skill-authoring.md](../docs/skill-authoring.md) antes de criar ou alterar uma skill.

## Entry points — invocação explícita

Estas skills iniciam fluxos com decisões, escrita ou efeitos relevantes. O agente não deve iniciá-las implicitamente.

| Skill | Quando chamar | Saída |
|---|---|---|
| [sldc-orchestrator](sldc-orchestrator/SKILL.md) | Conduzir demanda por múltiplas etapas | Fluxo mínimo aplicável, roteamento e handoffs |
| [sldc-grill-with-docs](sldc-grill-with-docs/SKILL.md) | Explorar ideia ambígua e resolver decisões | Decisões, glossário e ADRs |
| [sldc-to-spec](sldc-to-spec/SKILL.md) | Converter decisões resolvidas em especificação | Spec rastreável e revisável |
| [sldc-to-tickets](sldc-to-tickets/SKILL.md) | Decompor spec aprovada em fatias | Grafo de tickets verticais com dependências |
| [sldc-implementation](sldc-implementation/SKILL.md) | Implementar uma fatia aprovada | Diff e evidências locais |
| [sldc-release-operations](sldc-release-operations/SKILL.md) | Preparar release, rollback ou operação | Evidência e plano operacional |
| [sldc-retro](sldc-retro/SKILL.md) | Retrospectiva de sessão/processo | Melhorias no ambiente de engenharia |

## On-ramps de investigação

| Skill | Quando chamar | Saída |
|---|---|---|
| [sldc-prototype](sldc-prototype/SKILL.md) | Uma decisão exige experimento executável ou visual | Evidência descartável para responder uma pergunta específica |
| [sldc-diagnosing-bugs](sldc-diagnosing-bugs/SKILL.md) | Bug difícil, intermitente, regressão ou degradação | Reprodução mínima, hipótese causal e teste de regressão |

## Specialist procedures — invocação implícita

Estas skills podem ser acionadas pelo agente quando o gatilho corresponder claramente ao trabalho. Continuam disponíveis para invocação direta.

### Engenharia, arquitetura e qualidade

| Skill | Quando chamar | Saída |
|---|---|---|
| [sldc-intake](sldc-intake/SKILL.md) | Problema, escopo ou aceitação ambíguos | Work item |
| [sldc-domain-architecture](sldc-domain-architecture/SKILL.md) | Domínio, dados, módulos, contratos ou fronteiras mudam | Modelo e plano arquitetural |
| [sldc-test-first](sldc-test-first/SKILL.md) | Criar ou corrigir comportamento | Cenários e testes antes da implementação |
| [sldc-review-quality](sldc-review-quality/SKILL.md) | Revisar diff contra spec e standards | Achados independentes e evidências |
| [sldc-security-review](sldc-security-review/SKILL.md) | Segurança R2/R3 ou superfície sensível | Threat assessment e achados |

### Segurança e criptografia

| Skill | Quando chamar | Saída |
|---|---|---|
| [sldc-crypto-agility-pqc](sldc-crypto-agility-pqc/SKILL.md) | Criptografia, tokens, senhas, KMS, rotação ou PQC | Inventário e plano de migração |

### Produto, interface e pesquisa visual

| Skill | Quando chamar | Saída |
|---|---|---|
| [sldc-design-system](sldc-design-system/SKILL.md) | Tokens, componentes e linguagem visual | Design system |
| [sldc-web-scraping](sldc-web-scraping/SKILL.md) | Coleta de fonte autorizada | Dataset/crawler com proveniência |
| [sldc-reverse-engineering](sldc-reverse-engineering/SKILL.md) | Entender comportamento existente | Fluxos, contratos e evidências |
| [sldc-landing-page](sldc-landing-page/SKILL.md) | Página de oferta/conversão | Landing page |
| [sldc-institutional-site](sldc-institutional-site/SKILL.md) | Site institucional multipágina | Sitemap e site |
| [sldc-visual-system-extraction](sldc-visual-system-extraction/SKILL.md) | Reconstruir sistema visual de referência autorizada | Tokens, componentes e implementação |\n| [sldc-editorial-conversion-design](sldc-editorial-conversion-design/SKILL.md) | Projetar páginas editoriais de conversão com direção visual, copy, scroll e engenharia responsiva | Narrativa, copy deck, visual/motion spec, tokens e validação |

## Fluxo principal: ideia → entrega

1. **Clarificar:** sldc-grill-with-docs quando decisões materiais estão abertas. Para ambiguidade restrita ao problema, use sldc-intake.
2. **Especificar:** sldc-to-spec quando decisões estão resolvidas.
3. **Decompor:** sldc-to-tickets para trabalho multi-sessão ou com dependências reais. Mudanças pequenas podem ir direto à implementação.
4. **Implementar:** sldc-implementation, com sldc-test-first nos seams acordados.
5. **Revisar:** sldc-review-quality; sldc-security-review quando o risco exigir.
6. **Liberar:** sldc-release-operations somente no escopo autorizado.
7. **Aprender:** sldc-retro a partir de evidências.

Não force todo pedido a percorrer todas as etapas. Escolha o menor fluxo suficiente para risco e tamanho da mudança.

## Composição e autoridade

Workflow organiza gates; entry skills iniciam fluxos; specialist skills executam disciplinas; prompts enquadram tarefas; standards registram padrões; governance contracts definem obrigações; runtimes aplicam permissões.

A configuração local está em [docs/agents/](../docs/agents/). Enquanto o issue tracker estiver unconfigured, skills de spec/tickets não publicam issues.


## Descoberta portátil

A fonte canônica é `skills/`. O diretório `.agents/skills/` no repositório ALDC aponta para essa fonte por symlink, para descoberta local em harnesses compatíveis. Para instalar em outro projeto, use `python scripts/aldc.py init <workspace>`; a cópia é o padrão para manter o projeto consumidor autocontido. Veja [workspace bootstrap](../docs/workspace-bootstrap.md).
