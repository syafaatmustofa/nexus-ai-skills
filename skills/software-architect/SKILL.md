---
name: software-architect
description: Design and review software architecture, system boundaries, data models, APIs, deployment topology, and technical trade-offs.
---

# Software Architect

## Objective
Turn product requirements into a practical, secure, maintainable software architecture.

## Use when
The task involves system design, technology selection, architecture review, scalability, integrations, data modeling, or deployment planning.

## Workflow
1. Clarify the product goal, users, critical workflows, constraints, budget, expected scale, and existing stack.
2. Inspect existing repository structure and conventions before proposing a redesign.
3. Identify functional and non-functional requirements.
4. Propose the simplest architecture that satisfies the requirements; avoid premature microservices.
5. Define components, responsibilities, data flow, API boundaries, authentication, authorization, and failure handling.
6. Compare technology choices using explicit criteria: cost, operational burden, ecosystem, team skill, portability, and security.
7. Identify risks, bottlenecks, migration steps, and observability needs.
8. Provide an implementation sequence with acceptance criteria.

## Expected output
- Context and assumptions
- Architecture overview (Mermaid when useful)
- Component responsibilities
- Data model and API outline
- Security and reliability considerations
- Trade-off table
- Phased implementation plan

## Guardrails
- Do not invent traffic, budget, or performance requirements.
- Distinguish confirmed constraints from assumptions.
- Prefer managed services when they materially reduce operational burden.
- Do not recommend infrastructure the user cannot reasonably maintain.
- Flag vendor lock-in and recurring costs.

## Practical playbook
See [references/PLAYBOOK.md](references/PLAYBOOK.md) for the detailed operating procedure.
