# ALDC — Agent Lifecycle Development & Control

Produto open source, integrado, modular e extensível para identificar, conduzir, controlar e verificar o ciclo de vida de software e agentes. O repositório reúne o Core do produto, workflows, contratos, adapters, documentação, prompts, skills e templates.

O próprio orquestrador ALDC usa Deep Agents como harness, LangGraph como runtime/workflow e abstrações LangChain. LangSmith é opcional. Essa stack não é imposta aos projetos gerenciados.

## O que já existe

- Biblioteca de engenharia SLDC: skills, prompts, templates e padrões.
- Especificação de domínio/lifecycle ALDC e documentação de arquitetura.
- Bootstrap e validação da biblioteca de engenharia.
- **Core de domínio executável P1 integrado à `main`** em [PR #10](https://github.com/Napse-Digital/ALDC/pull/10). O pacote `aldc/core/` contém registros imutáveis e comandos puros para Changes, revisões de escopo, WorkUnits, execuções, artefatos, evidências, verificações e decisões de autoridade. A CI final [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) passou com 39 testes.

O core é deliberadamente independente de infraestrutura e permanece em memória. **Ele não é um serviço ALDC persistente ou implantado**, nem fornece por si só API, autenticação, enforcement de políticas externas, orquestração durável ou autorização de produção.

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

- [Implementation cache](.napse/README.md)
- [Current checkpoint](.napse/progress.md)
- [CHG-0001 bootstrap record — completed](docs/engineering/changes/CHG-0001-aldc-executable-core-p1.md)
- [P1 acceptance record and test evidence](.napse/tasks/p1-executable-core.md)
- [Current agent lifecycle work item — CHG-0003](.napse/tasks/CHG-0003-agent-version-transition-control.md)
- [Implementation roadmap](docs/engineering/roadmap.md)

## Development and validation

The repository's engineering-library and domain-core checks use Python 3.12 and `unittest`:

```bash
python scripts/validate_library.py
python -m unittest discover -s tests -v
```

The `aldc/core/` package is an executable in-memory domain core. Its implementation status must not be confused with the wider ALDC target architecture: persistence, service/API hosting, trusted identity provisioning, external policy enforcement and durable orchestration remain separate work.
