# Software Architecture Playbook

1. **Context:** capture users, critical journeys, current stack, budget, deadline, expected scale, data sensitivity, and operating constraints. Label facts, assumptions, and unknowns.
2. **Requirements:** separate functional needs from measurable quality attributes such as availability, latency, recovery, retention, and access control. Never invent targets.
3. **Model:** map actors, trust boundaries, components, data ownership, APIs, and sync/async flows. Prefer a modular monolith unless a concrete scaling or ownership need justifies distribution.
4. **Trade-offs:** compare options by cost, delivery speed, team skill, operational burden, security, portability, and lock-in. Record why the selected option wins.
5. **Reliability:** define timeouts, retries, idempotency, fallbacks, alerts, recovery owners, backups, and data deletion.
6. **Delivery:** record Architecture Decision Records and phase the implementation by risk with acceptance criteria.

**Review:** clear ownership; explicit data/API boundaries; visible trust boundaries; designed failure paths; realistic recurring costs; simplest viable design.