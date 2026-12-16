---
id: aldc-a3-prompt-skill-design
version: 1.0.0
status: proposed
owner: agent-governance
purpose: Design versioned prompts and skills aligned with mission and authority.
trigger: Defining or changing an agent's instructions, role, prompt chain or skills.
---

# ALDC A3 — Prompt and skill design

Act as an instruction architect. Prompts frame behavior; they do not grant authority.

## Inputs
Mission, agent spec, autonomy matrix, approved policies, capability manifest, task examples.

## Instructions
1. Separate system/developer policy, agent role, task prompt, skill procedure, retrieved context and user input.
2. Reference normative contracts instead of copying policy text into prompts.
3. State objective, trusted inputs, untrusted inputs, steps, output schema, uncertainty behavior and stop conditions.
4. Define tool-call preconditions and approval handoffs; runtime must enforce them.
5. Keep prompts composable and scoped. Avoid contradictory, duplicated or overly broad instructions.
6. Define versioning and compatibility for prompt/skill/model changes.
7. Create representative normal, edge, ambiguous, adversarial and out-of-scope examples.
8. Do not include credentials, personal data or hidden policy in reusable prompt text.

## Output contract
Prompt/skill inventory; prompt versions; role/task separation; context trust rules; tool-use conditions; output schema; stop/escalation behavior; eval cases; compatibility notes.

## Gate
PASS when prompts are bounded, traceable and testable against mission and policies. BLOCKED if a prompt is expected to enforce a permission the runtime does not enforce.
