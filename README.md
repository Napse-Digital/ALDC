# ALDC — Agent Lifecycle Development & Control

Produto open source, integrado, modular e extensível para identificar, conduzir, controlar e verificar o ciclo de vida de software e agentes. O repositório reúne o Core do produto, workflows, contratos, adapters, documentação, prompts, skills e templates.

O próprio orquestrador ALDC usa Deep Agents como harness, LangGraph como runtime/workflow e abstrações LangChain. LangSmith é opcional. Essa stack não é imposta aos projetos gerenciados.

## O que já existe

- Biblioteca de engenharia SLDC: skills, prompts, templates e padrões.
- Especificação de domínio/lifecycle ALDC e documentação de arquitetura.
- Bootstrap e validação da biblioteca de engenharia.
- **Core de domínio executável P1 integrado à `main`** em [PR #10](https://github.com/Napse-Digital/ALDC/pull/10). O pacote `aldc/core/` contém registros imutáveis e comandos puros para Changes, revisões de escopo, WorkUnits, execuções, artefatos, evidências, verificações e decisões de autoridade. A CI final [50197622336](https://github.com/Napse-Digital/ALDC/actions/runs/50197622336) passou com 39 testes.

O modelo e os comandos de domínio continuam puros e independentes de infraestrutura. O adaptador SQLite para persistir ChangeAggregates e emitir identificadores está sendo implementado em CHG-0012; até sua integração, o core não deve ser tratado como um registro durável. Mesmo após a integração, o adaptador local não será um serviço ALDC implantado e não fornecerá por si só API, autenticação, enforcement de políticas externas, orquestração durável ou autorização de produção.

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
- [CHG-0012 — durable Change registry and identifier allocation](docs/engineering/changes/CHG-0012-durable-change-registry.md)
- [ADR-0010 — durable Change persistence](docs/architecture/decisions/ADR-0010-durable-change-persistence.md)
- [P1 acceptance record and test evidence](docs/engineering/records/P1-executable-core.md)
- [Current agent lifecycle work item — CHG-0003](docs/engineering/records/CHG-0003-agent-version-transition-control.md)
- [Implementation roadmap](docs/engineering/roadmap.md)

## Development and validation

The repository's engineering-library and domain-core checks use Python 3.12 and `unittest`:

```bash
python scripts/validate_library.py
python -m unittest discover -s tests -v
```

The `aldc/core/` package retains a pure in-memory domain model. CHG-0012 adds an optional local SQLite repository adapter; it does not make the package a deployed service or provide trusted identity provisioning, external policy enforcement, distributed orchestration or production authorization.
