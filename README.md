# ALDC — Agent Lifecycle Development & Control

Produto open source, integrado, modular e extensível para identificar, conduzir, controlar e verificar o ciclo de vida de software e agentes. O repositório reúne o Core do produto, workflows, contratos, adapters, documentação, prompts, skills e templates.

O próprio orquestrador ALDC usa Deep Agents como harness, LangGraph como runtime/workflow e abstrações LangChain. LangSmith é opcional. Essa stack não é imposta aos projetos gerenciados.

## O que já existe

- Biblioteca de engenharia SLDC: skills, prompts, templates e padrões.
- Especificação de domínio/lifecycle ALDC e documentação de arquitetura.
- Bootstrap e validação da biblioteca de engenharia.
- O núcleo executável inicial está em desenvolvimento sob [CHG-0001](.napse/changes/CHG-0001-aldc-executable-core-p1.md); ainda não é um runtime completo nem um sistema persistente.

## Documentação de entrada

- [Agent instructions](AGENTS.md)
- [Glossary](GLOSSARY.md)
- [Product and repository architecture](docs/repository-architecture.md)
- [Architecture and decisions](docs/architecture/architecture.md)
- [Change-centered domain model](docs/domain/change-data-model.md)
- [Workflow and engineering gates](docs/workflow.md)
- [Security lifecycle](docs/security-lifecycle.md)
- [Agent lifecycle](aldc/README.md)

## Project continuity and active work

- [Project memory](.napse/README.md)
- [Current checkpoint](.napse/progress.md)
- [Active Change](.napse/changes/CHG-0001-aldc-executable-core-p1.md)
- [P1 work item and test plan](.napse/tasks/p1-executable-core.md)
- [Implementation roadmap](.napse/tasks/roadmap.md)

## Development and validation

The repository's existing engineering-library checks use Python 3.12 and `unittest`:

```bash
python scripts/validate_library.py
python -m unittest discover -s tests -v
```

The domain core is being introduced incrementally under `aldc/core/`. No API, persistence, or deployment guarantee is implied by the package's existence.
