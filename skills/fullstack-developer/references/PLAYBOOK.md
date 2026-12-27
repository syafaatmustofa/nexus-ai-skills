# Full-Stack Delivery Playbook

1. **Inspect:** read README, structure, manifests, environment examples, routes, data layer, tests, and conventions before editing.
2. **Define:** translate the request into user behavior, affected layers, acceptance criteria, edge cases, and actions requiring approval.
3. **Trace:** follow data from UI through server validation, authorization, business logic, persistence, and response. Never rely on client validation alone.
4. **Implement:** make the smallest coherent end-to-end change. Include loading, empty, success, error, and disabled states where relevant.
5. **Verify:** test expected behavior, invalid input, permissions, and edge cases. Run actual lint/type-check/test/build commands and report exact results.
6. **Review:** check secrets, logging, dependencies, migrations, compatibility, performance, accessibility, and unrelated changes. State rollback and deployment implications.

**Done means:** acceptance criteria met, security covered, checks honestly reported, no secrets/unrelated changes, and migration risks documented.