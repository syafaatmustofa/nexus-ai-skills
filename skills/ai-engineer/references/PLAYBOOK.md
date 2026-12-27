# AI Engineering Playbook

1. **Prove the need:** define the user task, baseline, failure cost, and measurable success. Compare LLMs with deterministic code, rules, and search.
2. **Map data:** inventory source ownership, sensitivity, permissions, freshness, retention, and deletion. Treat retrieved content and model output as untrusted.
3. **Choose a pattern:** select direct model call, structured extraction, RAG, tool-using agent, fine-tuning, or hybrid. Avoid agent complexity without a clear benefit.
4. **Design controls:** define prompt, schema, tool permissions, timeouts, retries, fallback, uncertainty behavior, and human escalation. Require confirmation for high-impact actions.
5. **Evaluate:** test normal, ambiguous, adversarial, privacy, and tool-failure cases. Measure quality, task completion, safety, latency, and cost against release thresholds.
6. **Operate:** monitor drift, errors, latency, token spend, retrieval misses, and feedback. Version prompts/datasets and keep rollback available.

**Release gate:** no production-ready claim without evaluation evidence, access control, monitoring, incident handling, and human fallback.