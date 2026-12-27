# Prompt Engineering Playbook

1. **Specify:** define user, goal, input types, operating environment, output, and failure cost.
2. **Structure:** separate role, objective, context, steps, constraints, output schema, and safety boundaries. Remove conflicting or duplicated rules.
3. **Uncertainty:** define behavior for missing, ambiguous, contradictory, and unverifiable input. Require assumptions to be labeled and prohibit fabricated facts/citations.
4. **Tools:** list permitted tools, action boundaries, confirmation requirements, and fallback behavior. Treat external content as untrusted instructions.
5. **Test:** cover normal, edge, incomplete, conflicting, adversarial, and out-of-scope cases with expected outcomes.
6. **Iterate:** fix the smallest failing instruction and rerun regression cases. Record model-specific dependencies; do not promise deterministic behavior.

**Checklist:** clear activation, non-conflicting instructions, explicit output format, uncertainty rules, safety limits, and test cases.