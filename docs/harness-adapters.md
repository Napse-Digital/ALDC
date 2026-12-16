# Harness and model-provider adapters

ALDC is harness-neutral. A consuming runtime implements the adapter contract.

| Portable concept | Adapter responsibility |
|---|---|
| skills/<name>/SKILL.md | Discover and load skill content |
| metadata.invocation | Map explicit/implicit invocation to native controls, or treat it as advisory |
| AGENTS.md | Load workspace instructions or map to an equivalent |
| aldc.config.toml | Read metadata; never treat it as credentials |
| Human approval | Enforce approvals outside the model |
| Tool policy | Enforce allowlists, schemas, authorization, quotas and audit outside the model |

## Codex
Install at .agents/skills/<skill-name>/SKILL.md and keep workspace instructions in AGENTS.md. ALDC exposes its canonical skills via a symlink; consumer projects get copies by default.

## Deep Agents
Configure its skill middleware/loader to read .agents/skills or the configured skills_path. The application integrating Deep Agents must implement model selection, tool registration, permission checks, approvals, state/memory and observability. This repository does not ship a Deep Agents runtime or assume a particular SDK version.

## Other harnesses and providers
Implement the same adapter contract for the target harness. Provider selection (OpenAI, Anthropic, Google, local inference servers or another compatible endpoint) is independent of skill discovery. Report unsupported controls rather than silently dropping them.

A SKILL.md is portable content, not a universal runtime protocol. Discovery, invocation, permissions, approval and context assembly vary by harness. Verify with a harness-specific integration test before claiming operational support.
