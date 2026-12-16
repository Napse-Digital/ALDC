# Skill authoring and lifecycle

## Purpose

A skill is a reusable procedure with a discoverable trigger. It should reduce repeated reasoning without hiding decisions or claiming authority it does not have.

## Invocation classes

Use `metadata.invocation` in SKILL.md:

- `explicit`: user-invoked entrypoint. The agent must not start it implicitly. Examples: orchestrators, grilling/interview flows, spec/ticket publication, implementation commands, retrospectives.
- `implicit`: specialist procedure the agent may invoke when the description clearly matches the work. It remains user-invocable.

This is portable repository metadata, not a platform enforcement mechanism. Platform adapters must map it to their native controls (for example, Claude Code's `disable-model-invocation` and Codex skill policy). Do not assume a platform honors this field without an adapter.

## Required structure

Every `skills/<skill-name>/SKILL.md` must contain:
- frontmatter `name` matching the directory;
- concise `description` with a recognizable trigger;
- `metadata.invocation` set to `explicit` or `implicit`;
- purpose, trigger/non-trigger, inputs, procedure, output contract, quality criteria and boundaries;
- handoff references when the procedure participates in a larger flow;
- evaluation cases for normal, boundary, adversarial and failure behavior.

Use [templates/skill.md](../templates/skill.md).

## Design principles

1. **One skill, one job.** Prefer composable procedures over one large role prompt.
2. **Make triggers discriminative.** State when to use and when not to use the skill.
3. **Separate entrypoints from procedures.** Explicit skills orchestrate; implicit skills provide reusable discipline.
4. **Keep policy in its authority layer.** Reference approved contracts; do not copy policy into prompts.
5. **Make handoffs explicit.** Name artifacts, state, decisions and evidence passed to the next skill.
6. **Make stopping behavior explicit.** Missing authority, critical evidence or safety controls means BLOCKED, not guessed.
7. **Prefer evidence over claims.** Commands, outputs and source references should be recorded.
8. **Avoid premature generality.** Add abstractions only when more than one real consumer needs them.
9. **Treat skills as versioned behavior.** A change to trigger, procedure or output contract can be behavior-breaking.
10. **Evaluate the skill itself.** Include cases where it should trigger, should not trigger, must stop, and must hand off.

## Promotion lifecycle

`draft → proposed → approved → deprecated → retired`

A skill is not promoted merely because its file exists. Promotion requires owner, review, evaluation evidence and compatible invocation metadata. Keep experimental skills separate from promoted skills.

## Review checklist

- Is the trigger specific enough to avoid false invocation?
- Is the procedure complete without being a generic checklist?
- Does it reuse existing skills rather than duplicate them?
- Are human decisions and external side effects explicit?
- Are outputs structured for the next stage?
- Are evaluation cases included?
- Does the catalog and orchestrator route to it?
