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

## ALDC Engineering Agent execution boundary

The initial Engineering Agent is an internal ALDC capability composed from Deep Agents and LangGraph. Its repository/tool effects are dispatched only through authorized WorkUnits linked to a Change and exact ScopeRevision. Exploratory Changes may be used for investigations and disposable prototypes; they are still governed ALDC work. A chat interaction that only explains or discusses code is not itself a repository execution.

The agent can work on ALDC's own repository and on other repositories, including NAF, Napse-Agents and product repositories, but only when each target is explicitly included in the accepted scope and authorized for the WorkUnit. Every mounted target is pinned to a repository identity and starting revision, with target-specific credentials, path/operation restrictions and effect checks. The agent receives no standing organization-wide repository token. The same policy applies to self-modification; the agent cannot change or activate its own permissions or approval boundary.

Reuse the existing ALDC skills, prompts, repository instructions, workspace bootstrap and domain records. Do not add a second task, approval or execution registry inside the harness. Harness request/results are projections of ALDC's WorkUnit and EngineeringExecution contracts.

## Multi-provider model composition

Provider choice is independent of harness choice and skill discovery. ALDC resolves an explicit runtime/model profile for the Engineering Agent; the first composition may use LangChain provider integrations behind an ALDC adapter. NAF owns the provider-neutral capability/effect contract. Do not create a competing provider protocol or vendor client inside the domain core.

A run pins its selected configuration and records the provider/model actually used. Provider fallback must be explicitly configured and recorded, never silent. Model calls that send repository code, prompts or context to an external service are data-egress effects and must pass the applicable authorization boundary. Credentials are injected through secret references and never stored in repository configuration, prompts or execution records. Report unsupported model features rather than silently dropping them.
