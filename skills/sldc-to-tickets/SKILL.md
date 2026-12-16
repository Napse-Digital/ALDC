---
name: sldc-to-tickets
description: "User-invoked decomposition of an approved spec into independently verifiable vertical slices with explicit dependency edges."
metadata:
  invocation: explicit
  version: 0.1.0
---

# SLDC To Tickets

## Purpose

Turn a reviewed specification into a task graph that can be implemented and verified in bounded units.

## Trigger and non-triggers

Use after a spec has been reviewed and the user requests implementation planning or ticket decomposition.
Do not use to resolve product uncertainty or to split work into arbitrary layer-based tasks.

## Inputs

- Reviewed spec and acceptance criteria.
- Repository structure, glossary and relevant ADRs.
- Available tracker configuration, if any.

## Procedure

1. Read the complete spec and relevant repository context.
2. Identify vertical slices: each ticket should deliver a narrow but complete, independently verifiable behavior across the necessary layers.
3. Identify prerequisite refactors. Keep a refactor separate when it creates a real seam or enables later slices.
4. Declare blocking edges only where a prerequisite genuinely prevents work from starting.
5. Treat wide mechanical refactors as expand → migrate in bounded batches → contract, preserving a green integration point where feasible.
6. Size each ticket for one focused implementation session, with clear acceptance criteria and test evidence.
7. Identify the ready frontier: tickets whose blockers are complete.
8. Present titles, behavior delivered, acceptance criteria, blockers and ordering. Wait for approval before publication.
9. If `docs/agents/issue-tracker.md` is unconfigured, keep the breakdown as a draft in the conversation. Do not assume GitHub Issues or create local files without permission.
10. If a tracker is configured, publish only after explicit user authorization, using its native dependency relationships where available.

## Output contract

A dependency graph of vertical slices. Each ticket includes title, user-visible behavior, acceptance criteria, blockers, test evidence and status.

## Quality criteria

- Each slice is independently demonstrable.
- Dependencies are minimal and justified.
- The graph has no cycles.
- Tickets do not restate the entire spec.
- Wide refactors use a safe migration sequence.

## Boundaries

- Must not publish issues, labels or comments without explicit authorization.
- Must not close or mutate a parent issue.
- Must not mark a ticket ready for agents before acceptance and dependency review.

## Handoffs

The approved task graph is consumed by `sldc-implementation` ticket by ticket, or by a future parallel execution orchestrator.

## Evaluation cases

- Normal: multi-layer feature decomposes into end-to-end slices.
- Boundary: small one-session change; recommend direct implementation, not ticket overhead.
- Adversarial: spec contains a cycle in dependencies; report and resolve before publication.
- Failure/recovery: tracker config is absent; provide a draft only and stop before side effects.
