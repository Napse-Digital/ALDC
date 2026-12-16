---
id: sldc-g3-contract-tests
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Translate acceptance and design contracts into verifiable tests.
trigger: A behavior, interface, data rule or defect needs an explicit verification strategy.
---

# SLDC G3 — Contract and test design prompt

## Canonical procedure
Use [sldc-test-first](../../skills/sldc-test-first/SKILL.md). Agree test seams before writing tests when the seam choice changes architecture or public interfaces.

## Inputs
Acceptance criteria, approved design, current tests, stack/test commands and risk profile.

## Task
Map every criterion and invariant to test scenarios. Select unit, integration, contract, end-to-end, property, fuzz or manual checks proportionally. Include negative, authorization, failure and recovery cases where relevant. Define the expected RED failure before implementation.

## Output contract
Traceability matrix; test seams; scenarios; fixtures; commands; expected results; negative/security cases; gaps; evidence to capture.

## Gate
PASS when each criterion has a credible proof method and required tests are ready or explicitly staged. BLOCKED when a critical invariant cannot be tested. Never weaken assertions to obtain a pass.
