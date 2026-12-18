# ADR-0003 — Agent specification authority and NAF boundary

- **Status:** accepted as architectural direction; implementation pending
- **Date:** 2026-12-17

## Context

ALDC must govern the engineering lifecycle of agents without duplicating the general-purpose agent foundation. NAF must remain reusable by consumers that do not use ALDC. The schema, the chosen values, runtime configuration and lifecycle record have different authorities.

## Decision

1. NAF owns the agent meta-model, schemas, structural validation and technical identity mechanism.
2. ALDC determines the values and engineering requirements for each managed agent, stores/version-controls the approved engineering specification, and owns the canonical agent registry/registration record, lifecycle record and lifecycle decisions.
3. NAF allocates and maintains technical agent identity. ALDC references that identity; it does not create a competing technical identity.
4. NAF determines and materializes runtime bindings/configuration within approved requirements and constraints.
5. NAF/runtime reports execution and availability facts. ALDC owns engineering lifecycle state, qualification, approval and release record.
6. Napse defines organization-wide requirements for security, privacy and autonomy. ALDC translates applicable requirements into engineering obligations; NAF enforces runtime controls.

## Consequences

- ALDC–NAF needs an explicit versioned integration contract.
- An agent may have a canonical registry record in ALDC and a runtime binding in NAF while not qualified or authorized for production.
- A specification may be approved in ALDC before runtime binding/configuration is complete.
- Runtime state must never silently overwrite lifecycle state.
- Changes to NAF schemas require compatibility/versioning and impact analysis for ALDC.

## Alternatives rejected

- NAF owns the canonical agent registry and ALDC only references it: rejected because the operational/engineering registration record belongs to ALDC. NAF remains responsible for the technical identity mechanism and runtime bindings.
- NAF owns all agent specification values and lifecycle decisions: rejected because it moves engineering authority and release governance into a general-purpose runtime foundation.
- Merge ALDC and NAF into one framework: rejected because their responsibilities and reuse boundaries differ.
