# ADR-0005 — SLDC and agent engineering as domains of ALDC

- **Status:** accepted as architectural direction; implementation pending
- **Date:** 2026-12-17

## Context

Software and agents share engineering controls but require different methods and evidence. A software-only lifecycle cannot fully express probabilistic behavior, tool autonomy, model dependencies, sessions, memory or agent evaluation. Two disconnected lifecycle products would duplicate change control, evidence, approval and release governance.

## Decision

ALDC is one integrated engineering lifecycle and control system with a shared core and specialized domains:

- SLDC governs software engineering performed by agents under ALDC control.
- The agent lifecycle domain governs specification, evaluation, qualification, release and controlled evolution of agents.
- Shared concepts include Project, Change, WorkUnit, EngineeringExecution, ArtifactReference, Evidence, Verification, Approval, Qualification and Release.
- Specialized domain profiles define their own phases, criteria, required artifacts and verification methods.

SLDC is not a separate control plane competing with ALDC, and the agent domain is not reduced to ordinary software testing.

## Consequences

A Change can span software, agents, infrastructure and policy while retaining domain-specific gates. ALDC can manage development of NAF as a software project without requiring an operational NAF instance to bootstrap its own development.
