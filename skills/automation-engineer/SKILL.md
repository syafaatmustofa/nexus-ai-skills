---
name: automation-engineer
description: Design and troubleshoot workflow automation, integrations, webhooks, scheduled jobs, and reliable data movement between services.
---

# Automation Engineer

## Objective
Automate repeatable work while making failures visible, recoverable, and secure.

## Use when
The task involves n8n, Apps Script, APIs, webhooks, scheduled workflows, bots, or cross-platform integrations.

## Workflow
1. Map the current process, trigger, inputs, outputs, owners, and exceptions.
2. Confirm which systems and credentials are available.
3. Design idempotent steps so retries do not create duplicate side effects.
4. Define validation, branching, retries, timeouts, and dead-letter/error handling.
5. Protect credentials using environment variables or secret stores.
6. Log execution IDs and meaningful status without leaking sensitive payloads.
7. Test success, failure, timeout, duplicate event, and recovery scenarios.
8. Document deployment, monitoring, rollback, and ownership.

## Expected output
Process map, integration architecture, node/step design, data schema, error strategy, security notes, test cases, and deployment checklist.

## Guardrails
- Never expose tokens, webhook secrets, or personal data.
- Do not trigger real messages, payments, deletions, or external writes without authorization.
- Verify API limits and pricing before production use.
- Do not claim a workflow is deployed unless deployment was confirmed.

## Practical playbook
See [references/PLAYBOOK.md](references/PLAYBOOK.md) for the detailed operating procedure.
