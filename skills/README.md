# Catálogo de skills

Skills são procedimentos reutilizáveis com gatilho, entradas, etapas, critérios de qualidade, limites e saída. Não são agentes autônomos, não concedem permissões e não substituem contratos, standards ou gates.

## Orquestração e ciclo SLDC

| Skill | Quando chamar | Saída |
|---|---|---|
| `sldc-orchestrator` | Conduzir demanda por múltiplos gates | Plano de execução, roteamento, estados e handoff |
| `sldc-intake` | Problema/escopo/aceitação ainda ambíguos | Work item |
| `sldc-domain-architecture` | Domínio, dados, módulos, contratos ou fronteiras mudam | Modelo e plano arquitetural/ADR |
| `sldc-test-first` | Criar ou corrigir comportamento | Cenários e testes antes da implementação |
| `sldc-implementation` | Implementar plano aprovado em fatias | Diff e validação local |
| `sldc-review-quality` | Revisar implementação e qualidade | Achados e evidências |
| `sldc-security-review` | Segurança R2/R3 ou superfície sensível | Threat assessment, achados e gate |
| `sldc-release-operations` | Release, deploy, rollback e operação | Checklist e evidência operacional |

## Segurança e criptografia

| Skill | Quando chamar | Saída |
|---|---|---|
| `sldc-crypto-agility-pqc` | Criptografia, assinatura, tokens, senhas, KMS, rotação, migração de algoritmo ou PQC | Inventário criptográfico, abstrações e plano de migração |

Consulte também [standards/cryptography/crypto-agility-pqc.md](../standards/cryptography/crypto-agility-pqc.md) e mantenha [crypto-inventory.yaml](../standards/cryptography/crypto-inventory.yaml) atualizado.

## Produto, interface e pesquisa visual

| Skill | Quando chamar | Saída |
|---|---|---|
| `sldc-design-system` | Tokens, componentes e linguagem visual | Design system |
| `sldc-web-scraping` | Coleta de fonte autorizada | Dataset/crawler com proveniência |
| `sldc-reverse-engineering` | Comportamento de sistema existente | Fluxos, contratos e evidências |
| `sldc-landing-page` | Página de oferta/conversão | Landing page |
| `sldc-institutional-site` | Site institucional multipágina | Sitemap e site |
| `sldc-visual-system-extraction` | Extrair/reconstruir sistema visual autorizado | Tokens, componentes e implementação independente |

A skill de extração visual compõe scraping + engenharia reversa + design system. Carregue as skills individuais somente quando executar uma etapa isolada ou com escopo separado.

## Como chamar

Use uma instrução com objetivo, alvo, contexto, limites e critério de saída. Exemplos:

- `Use sldc-orchestrator para conduzir esta feature no SLDC; leia o work item e identifique gates.`
- `Use sldc-domain-architecture para avaliar a mudança de contrato e apresentar alternativas antes de editar.`
- `Use sldc-security-review com perfil R3 para revisar autenticação e fronteiras de confiança.`
- `Use sldc-crypto-agility-pqc para inventariar os usos criptográficos e propor migração sem alterar chaves ou produção.`
- `Use sldc-visual-system-extraction para analisar esta referência autorizada e produzir um sistema visual independente.`

Carregar uma skill não significa executá-la cegamente: verifique entradas, permissões, riscos e aprovações.

## Composição e autoridade

- Workflow organiza estados e gates.
- Skill executa procedimento.
- Prompt enquadra uma tarefa de modelo.
- Standard registra solução técnica e trade-offs.
- Governance contract define regra normativa e enforcement.
- Runtime e sistema operacional aplicam permissões.

A skill não autoriza acesso a sites, sistemas, credenciais, dados ou produção. A pessoa responsável decide escopo, arquitetura de alto impacto, aceitação de risco, merge e publicação.
