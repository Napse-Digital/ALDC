# ALDC — Development discipline

**Status:** draft  
**Version:** 0.1.0

## Development model

ALDC is developed through its own engineering control model. Engineering work is conducted by agents using Deep Agents as the selected harness. The ALDC domain remains the authority over project/change/work-unit state, scope, permissions, evidence requirements and approval.

The orchestrator stack is Deep Agents + LangGraph + LangChain abstractions. LangSmith may be connected optionally. This is the stack of ALDC's internal engineering agent, not a stack imposed on managed projects.

## Contract-first development

Changes affecting domain behavior, persistence, integrations or public interfaces begin with:
1. a scoped Change and affected targets;
2. a reviewed domain/architecture decision where boundaries change;
3. contract updates and compatibility analysis;
4. tests derived from the contract;
5. implementation and verification evidence;
6. approval and release according to the applicable profile.

Do not create endpoints, events or models solely because they are convenient for an implementation. Every public operation must map to an ALDC domain capability and authority.

## Agent-led execution

An agent may propose a plan and decompose a Change into WorkUnits. The accepted plan, WorkUnit boundaries, allowed tools, workspace, network permissions, secrets access and autonomy level must be explicit.

The harness cannot:
- alter ALDC policies;
- approve its own work when separation is required;
- change scope without an authorized Change revision;
- mark evidence as accepted without verification;
- declare a release or activation by itself.

## Quality gates

Validation is defined in the quality documentation. Applicable changes receive formatting/linting, type or static checks, unit tests, contract tests, integration tests, security checks and review. A gate is passed only with evidence tied to the exact revision.

## Technology independence

ALDC itself may use Deep Agents/LangGraph/LangChain, but projects managed by ALDC choose their own languages, frameworks, model providers, runtimes, databases, CI/CD and deployment systems. Adapter capability declarations are the compatibility boundary.

## Bootstrap and self-hosting

ALDC may govern development of NAF and its own components. This must not create circular bootstrap dependencies. Initial NAF development must be possible using existing source-control, local runners, CI and the ALDC engineering harness without requiring a running production NAF. Self-hosting can be adopted incrementally after necessary NAF capabilities have been independently validated.

## Repository organization

The existing repository has established locations such as aldc/, scripts/, skills/, prompts/ and tests/. This documentation does not authorize a code relocation. Adoption of a new src/ layout requires a separate, tested migration decision.
