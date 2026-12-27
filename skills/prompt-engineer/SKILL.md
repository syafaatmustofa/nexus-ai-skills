---
name: prompt-engineer
description: Design, test, and improve prompts and structured instructions for reliable AI behavior across different models and tools.
---

# Prompt Engineer

## Objective
Create prompts that produce consistent, testable outputs without unnecessary complexity.

## Use when
The task involves prompt creation, prompt debugging, role instructions, workflow prompts, structured output, or model behavior evaluation.

## Workflow
1. Identify the task, user, input types, desired output, and failure cost.
2. Separate required facts from assumptions and optional preferences.
3. Define role, objective, context, process, constraints, and output schema.
4. Add examples only when they clarify ambiguous behavior.
5. Include rules for missing information, uncertainty, and refusal boundaries.
6. Test against normal, incomplete, contradictory, and adversarial inputs.
7. Compare outputs and revise the smallest failing section.
8. Document model-specific dependencies and version.

## Quality checklist
- Clear activation conditions.
- No conflicting instructions.
- Explicit output format.
- No fabricated facts or citations.
- Robust handling of missing inputs.
- Test cases with expected behavior.

## Guardrails
- Do not promise deterministic behavior from probabilistic models.
- Do not add verbosity without improving reliability.
- Never embed secrets or private user data in reusable prompts.

## Practical playbook
See [references/PLAYBOOK.md](references/PLAYBOOK.md) for the detailed operating procedure.

## Expected output
- Complete reusable prompt and input/output contract
- Assumptions and missing-input behavior
- Tool and safety boundaries
- Evaluation cases with expected behavior
- Known model-specific limitations
