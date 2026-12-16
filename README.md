# SLDC — Kit operacional de engenharia de software

Este repositório define um sistema reutilizável para transformar problemas de negócio em software confiável, com agentes de programação como ferramentas supervisionadas — não como substitutos da responsabilidade de engenharia.

O kit é **agnóstico de linguagem, framework e provedor de IA**. Ele estabelece controles e artefatos comuns; cada produto adapta comandos, testes, infraestrutura e requisitos regulatórios ao seu domínio.

## O que este repositório entrega

- Um workflow com gates verificáveis, da entrada de uma demanda à operação.
- Um catálogo de capacidades e ferramentas mínimas para operar o ciclo.
- Regras para arquitetura proporcional ao problema, TDD, revisão e entrega.
- Um modelo de segurança para agentes com acesso ao terminal e ao sistema de arquivos.
- Convenções de contexto, memória e skills versionadas.
- Templates reutilizáveis para demandas, decisões arquiteturais, skills e releases.

## Princípio operacional

**A pessoa responsável decide o que construir e responde pelo resultado. O agente pode investigar, propor, implementar e validar dentro de um escopo limitado.**

Não existe autorização implícita para alterar produção, expor credenciais, ampliar permissões, instalar dependências, mudar infraestrutura ou executar operações destrutivas.

## Começar

1. Leia [AGENTS.md](AGENTS.md). Ele define as regras que qualquer agente de código deve seguir neste repositório.
2. Consulte o [workflow](docs/workflow.md) para entender estados, gates e entregáveis.
3. Use [templates/work-item.md](templates/work-item.md) para registrar uma demanda.
4. Registre decisões arquiteturais em [templates/adr.md](templates/adr.md).
5. Adapte a [toolchain](docs/toolchain.md) à stack real do projeto antes de ativar automações.
6. Use o [checklist de adoção](docs/adoption-checklist.md) para aplicar o kit em um repositório existente.
7. Consulte o [catálogo de skills](skills/README.md) para tarefas especializadas.

## Mapa do repositório

| Caminho | Responsabilidade |
|---|---|
| `AGENTS.md` | Instruções globais para agentes de código |
| `docs/operating-model.md` | Princípios e limites do sistema |
| `docs/workflow.md` | Workflow executável e gates |
| `docs/toolchain.md` | Capacidades e ferramentas necessárias |
| `docs/architecture.md` | Domínio, fronteiras e decisões de arquitetura |
| `docs/agent-security.md` | Isolamento, permissões e threat model |
| `docs/quality-engineering.md` | TDD, testes, revisão e qualidade |
| `docs/agent-context.md` | Contexto, memória e skills |
| `docs/delivery-operations.md` | CI, releases, deploy e operação |
| `docs/measurement.md` | Métricas de qualidade, custo e aprendizado |
| `docs/adoption-checklist.md` | Aplicação do kit em cada repositório |
| `templates/` | Artefatos reutilizáveis |
| `skills/` | Procedimentos especializados para agentes |
| `.github/` | Templates de issues e pull requests |

## O que não é imposto

Este kit não exige microserviços, monorepo, Clean Architecture, event sourcing, Kubernetes, múltiplos agentes, RAG, MCP ou uma ferramenta específica de IA. Cada camada precisa justificar seu custo com uma necessidade observada.

Também não define comandos de build ou CI para linguagens ainda não escolhidas. O projeto deve declarar esses comandos em seu próprio perfil técnico antes de habilitar gates automatizados.

## Modos de trabalho

Toda iniciativa declara um modo:

- **Entrega:** software destinado a usuários, operação ou receita. Prioriza estabilidade, domínio, segurança, manutenção e custo total.
- **Aprendizagem:** experimento técnico com hipótese explícita. Pode testar ferramentas e arquiteturas novas, mas deve permanecer isolado até que exista uma decisão consciente de adoção.

Um experimento não se torna dependência de produção apenas porque funcionou uma vez.

## Estado do kit

Esta é a baseline inicial. Ela define contratos operacionais e templates; não afirma que todos os controles já estejam automatizados. Cada repositório consumidor deve identificar o que é obrigatório, condicional ou ainda não implementado.

- [Segurança no ciclo de vida](docs/security-lifecycle.md) | Perfis de risco R0–R3 e controles proporcionais da arquitetura ao runtime.
