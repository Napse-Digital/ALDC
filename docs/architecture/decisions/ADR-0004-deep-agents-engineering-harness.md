# ADR-0004 — Deep Agents as the ALDC engineering harness

- **Status:** accepted as architectural direction; implementation pending
- **Date:** 2026-12-17

## Context

ALDC engineering is conducted by agents. It needs a harness for planning, delegation, tool use, context management and execution. The harness is not the ALDC domain authority and must not be imposed on managed projects.

## Decision

Deep Agents is the selected harness for agents conducting engineering work inside ALDC. ALDC's orchestrator uses LangGraph as its workflow/runtime orchestration layer and may use LangChain abstractions. LangSmith remains optional for observability and evaluation.

The harness is integrated through an adapter. ALDC owns WorkUnits, scope, criteria, permissions, lifecycle transitions, evidence acceptance and approvals. Deep Agents owns its internal run/trajectory mechanics and reports outcomes and evidence references.

Chavess is not a required component, upstream authority or dependency in this baseline.

## Consequences

- Harness details are isolated behind an adapter contract.
- Deep Agents can be upgraded or replaced without changing ALDC domain semantics, subject to adapter conformance.
- The ALDC harness is not a runtime requirement for agents managed by ALDC.
- NAF remains a separate general-purpose agent foundation; Deep Agents is not a substitute for NAF.
