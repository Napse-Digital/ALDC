# ADR-0008 — Approved agent version transitions and exact-version checkpoint recovery

- **Status:** accepted as ALDC lifecycle direction; implementation in progress
- **Date:** 2026-12-18

## Context

ALDC owns the canonical agent registration and the approved engineering version for each project-specific agent instance. NAF owns technical identity and execution/runtime operations. A version update or rollback cannot overlap with execution under the source version: admission must close and all running executions must be interrupted before the target version is approved and activated.

Rollback must restore interrupted executions from where they stopped. Their checkpoint state belongs to the runtime that created it; it must not be copied into ALDC or migrated implicitly across specification versions.

The project Git repository remains the source of truth for versioned agent specifications. ALDC needs only the current approved immutable Git reference; a separate NAF artifact registry would duplicate that source of truth.

## Decision

1. **One active version:** each project-specific agent registration has exactly one current version. A pending transition blocks new execution admission while leaving the current version pointer unchanged.
2. **Dual version identity:** each AgentVersionReference carries a declared semantic specification_version plus an immutable Git version_ref identifying repository, full commit SHA, repository-relative specification path and specification digest. The semantic label is descriptive; the Git ref is the unique artifact identity. Two commits may share a semantic label but are still different versions. Git retains prior specification versions; ALDC does not maintain a second version archive.
3. **Transition sequence:** ALDC begins a transition; NAF/runtime closes admission and interrupts every execution running against the exact source version; ALDC validates a quiescence receipt; a human formally approves; ALDC activates the target version. Update and rollback use the same sequence.
4. **Quiescence proof:** activation is blocked unless the receipt matches the agent, source semantic specification_version, immutable source version_ref and transition, confirms closed admission and zero running executions, and contains one checkpoint carrying both exact version identifiers for every execution observed as running.
5. **Approval attribution:** author and approver may be the same person. Approval and activation are separate operations. The current version pointer changes only at activation after approval.
6. **Interruption record:** ALDC retains each interruption's cause (update or rollback), transition reference and opaque checkpoint metadata needed for recovery. ALDC does not retain a complete history of every version, approval or rollback.
7. **Exact-version resume:** activation returns only unresumed checkpoints whose semantic specification_version and immutable version_ref both equal the newly active version. A checkpoint can resume only under the exact specification version that created it; cross-version state migration is not implied.
8. **External effects:** checkpoint metadata retains unresolved invocation references. NAF must reconcile each unresolved external effect to a confirmed outcome before resumption. Confirmed completed effects are not replayed. Completed effects are not automatically compensated.
9. **No overlapping recovery transitions:** another version transition is blocked while the current active version still has interrupted checkpoints awaiting their required resume receipt. This preserves the ability to correlate each resume with the activation that selected it.
10. **Fail closed:** if NAF cannot prove quiescence, ALDC leaves the registration unavailable in its pending transition. It must not approve or activate the target version based on a timeout, partial receipt or assumed cancellation.

## Consequences

- The active version remains visible as the old version during interruption and approval; execution is disabled until activation.
- NAF owns checkpoint bytes, restore mechanics and runtime execution. ALDC stores only checkpoint references/descriptors and lifecycle attribution.
- Rollback can select checkpoints from an earlier Git version without storing the full version history in ALDC.
- External effects that cannot be reconciled keep their execution from resuming.
- Runtime adapters must implement and prove their interruption/checkpoint/resume capability before advertising it. The current NAF workstream provides contracts and ports, not a general execution worker or durable checkpoint backend.
- The ALDC domain core remains independent of NAF SDK/HTTP types; an infrastructure adapter maps the NAF contract to ALDC receipt objects.

## Alternatives considered

- **Switch the current version pointer immediately at request time:** rejected because old-version work could continue after the pointer changes.
- **Approve and activate before proving quiescence:** rejected because old work may still execute concurrently with the new version.
- **Cancel and restart executions:** rejected because the required rollback behavior is resume from checkpoint, not restart from zero.
- **Resume under a different version:** rejected because runtime state compatibility is not guaranteed.
- **Store every version and approval in ALDC:** rejected because Git already retains immutable version artifacts and the owner chose to keep only the latest approved pointer in ALDC.
- **Create a second central NAF artifact store:** rejected because it duplicates GitHub as source of truth.
