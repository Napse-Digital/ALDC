---
id: sldc-g1-discovery
version: 1.1.0
status: proposed
owner: engineering-governance
purpose: Establish an evidence-based model of the existing system and problem.
trigger: Intake is sufficiently clear and implementation context is not yet proven.
---

# SLDC G1 — Discovery prompt

## Canonical procedures
- Use [sldc-reverse-engineering](../../skills/sldc-reverse-engineering/SKILL.md) when behavior must be inferred from an existing application or permitted external reference.
- Use [sldc-domain-architecture](../../skills/sldc-domain-architecture/SKILL.md) when repository code, domain, data or contracts need to be mapped.

## Inputs
Accepted work item, repository/ref, documentation, authorized logs/telemetry and system owners.

## Task
Establish current behavior and system context before design. Separate facts, inferences, hypotheses and unknowns. Map relevant actors, components, data flows, trust boundaries, dependencies, failure modes and compatibility surfaces. Do not edit implementation files.

## Output contract
System map; relevant components/files; current behavior; data/sequence flow; dependencies; evidence register; risks/trust boundaries; compatibility concerns; discovery gaps; proposed scope boundary.

## Gate
PASS when the problem is located and solution-changing uncertainties are resolved or explicitly accepted. BLOCKED if required evidence or access is unavailable. Do not present an implementation plan as a discovery finding.
