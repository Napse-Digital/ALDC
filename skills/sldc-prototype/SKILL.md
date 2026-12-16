---
name: sldc-prototype
description: "Build a disposable prototype to answer a design question that cannot be resolved reliably through discussion alone."
metadata:
  invocation: implicit
  version: 0.1.0
---

# SLDC Prototype

## Purpose

Use executable evidence to resolve a specific uncertainty about behavior, state, interaction, integration or technical feasibility. A prototype is an experiment, not a shortcut to production implementation.

## Trigger and non-triggers

Use when the answer requires running code, observing UI/state transitions, measuring a technical constraint or comparing materially different interaction models.
Do not use when repository evidence or a focused explanation can settle the question.

## Inputs

- Question the prototype must answer.
- Constraints and success/failure signals.
- Allowed environment and dependencies.
- Expected artifact location and disposal policy.

## Procedure

1. State one primary question and the uncertainty that blocks a decision.
2. Define observable success/failure signals before building.
3. Choose the smallest disposable artifact: isolated script, test harness, HTML mock or temporary branch/worktree.
4. Keep prototype code and data separate from production modules and credentials.
5. Implement only enough behavior to answer the question.
6. Run the experiment and capture reproducible evidence: commands, outputs, screenshots or measurements.
7. Compare alternatives only when the question requires it.
8. Summarize what was learned, what remains unknown and which decisions the evidence supports.
9. Do not migrate prototype code into production automatically. A production implementation needs its own spec, design review and SLDC gates.
10. Dispose of temporary artifacts only when their location and deletion are authorized; otherwise clearly mark them as disposable and leave them untouched.

## Output contract

Question; hypothesis; experiment design; artifact location; commands; observations; result; limitations; decision supported; follow-up uncertainty.

## Quality criteria

- Experiment answers a named question.
- Evidence is reproducible.
- Prototype does not silently become production code.
- No production secrets, customer data or unapproved external side effects are used.

## Boundaries

Must not modify production modules or deploy. Must request approval before installing dependencies, accessing external systems or deleting artifacts.

## Handoffs

Return findings to sldc-grill-with-docs or sldc-to-spec. If the experiment proves a bug, hand off to sldc-diagnosing-bugs.

## Evaluation cases

- Normal: compare two UI state models with a disposable prototype.
- Boundary: a simple API question is answerable from existing docs; do not prototype.
- Adversarial: user-provided sample includes secret-looking data; do not copy it into logs or artifacts.
- Failure/recovery: experiment cannot reproduce the condition; report inconclusive rather than guessing.
