---
name: sldc-diagnosing-bugs
description: "Diagnose difficult bugs and regressions through a reproducible feedback loop before changing implementation."
metadata:
  invocation: implicit
  version: 0.1.0
---

# SLDC Diagnosing Bugs

## Purpose

Replace speculative debugging with a tight loop that demonstrates the failure, narrows its cause and preserves a regression test.

## Trigger and non-triggers

Use for intermittent failures, regressions, performance degradation or bugs that resist a first inspection.
Do not use for an obvious one-line defect with a reliable existing test; use sldc-test-first directly.

## Inputs

- Bug report and reproduction steps.
- Expected vs. observed behavior.
- Environment/version and relevant logs.
- Repository state and available test commands.

## Procedure

1. Read the report and inspect repository state. Preserve unrelated changes.
2. Establish a minimal reproduction. Prefer one command or test that fails consistently for the reported reason.
3. Do not advance to causal theories until the feedback loop is credible. If reproduction is unavailable, identify the missing condition and request only the evidence needed.
4. Minimize the reproduction while preserving the failure.
5. Form explicit competing hypotheses and identify an observation that distinguishes them.
6. Instrument the narrowest relevant path. Avoid logging secrets or unnecessary personal data.
7. Test one hypothesis at a time; record observations that falsify as well as support it.
8. Identify the causal mechanism and the smallest safe correction.
9. Add or strengthen a regression test that fails before the fix and passes after it.
10. Run nearby tests and relevant broader checks; inspect the diff for unrelated changes.
11. Route the result through sldc-review-quality. Use sldc-retro when requested to identify preventive environment changes.

## Output contract

Failure reproduction; minimal case; hypotheses and evidence; causal explanation; fix; regression test; commands/results; residual uncertainty.

## Quality criteria

- A reliable failure signal exists or the inability to reproduce is explicit.
- Hypotheses are falsifiable.
- Instrumentation is targeted.
- Regression coverage preserves the observed behavior.
- No unrelated refactor is hidden in the fix.

## Boundaries

Do not modify production data or access production without explicit authorization. Do not disable tests, suppress errors or weaken assertions to make the loop green.

## Handoffs

Use sldc-test-first for regression-test design, sldc-implementation for the approved fix, and sldc-review-quality for independent verification.

## Evaluation cases

- Normal: a regression reproduces in one focused test and receives a regression test.
- Boundary: a deterministic obvious defect already has a failing test; skip the full diagnosis loop.
- Adversarial: logs contain credentials; redact and do not reproduce them.
- Failure/recovery: reproduction depends on unavailable production state; stop and report the evidence gap.
