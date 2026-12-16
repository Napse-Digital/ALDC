# Workspace bootstrap and portability

ALDC is a reusable engineering library, not a model runtime. It prepares workspaces without prescribing language, architecture, model provider or harness.

## Canonical skills and discovery
- skills/ is the canonical versioned source.
- .agents/skills/ is the repository-local discovery location used by Codex-compatible environments. In ALDC itself it is a symlink to ../skills, avoiding duplicate sources.
- Consumer projects receive a copy by default: python scripts/aldc.py init <workspace> --mode empty.
- Use --skills symlink only when the ALDC checkout has a stable path. A symlink can break if the library moves.
- install-skills updates only skills and does not generate project scaffolding.
- Existing files are preserved unless --overwrite is explicitly supplied.

## Empty workspace
init --mode empty requires an empty directory. It creates AGENTS.md, docs/project-profile.md, aldc.config.toml, .agents/skills and .aldc/bootstrap.json. The profile and provider/harness fields remain unconfigured.
It does not initialize Git, choose a language/framework/database, create CI, install packages, provision infrastructure, create credentials or select a model.

## Existing workspace
init --mode existing augments without replacing existing files. Existing AGENTS.md, profile, config, manifest and skill files are preserved. The installer writes `.aldc/AGENTS.addendum.md` as a separate integration note; review it and merge only applicable guidance into the existing AGENTS.md. --overwrite can replace generated files and installed skill content; it does not delete unrelated files.

## Harness and provider neutrality
aldc.config.toml is metadata, not runtime configuration or credentials.
- Codex: use .agents/skills/<skill>/SKILL.md and workspace AGENTS.md.
- Deep Agents: configure the application's skill middleware/loader to read .agents/skills or the skills_path in config. The integration application still implements model selection, tools, permissions, approvals, memory and observability.
- Other harnesses: map skill discovery and invocation metadata to native controls. Do not assume metadata.invocation is enforced automatically.
- Any LLM provider (hosted or local) can be selected by the consuming runtime. Provider-specific SDKs and credentials do not belong in this library.

## Safety boundary
Bootstrap is a file initializer, not a security boundary. It cannot enforce human approval or stop a harness using tools. Permissions and consequential-action approvals must be enforced outside the model, deny by default. Human approval remains required for architecture, dependencies, permissions, migrations, release and merge.
