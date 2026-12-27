# Automation Engineering Playbook

1. **Map:** document trigger, inputs, transformations, systems, outputs, owners, frequency, volume, exceptions, and manual steps.
2. **Contracts:** define payload schema, required fields, validation, correlation IDs, time zone, rate limits, and retention. Confirm credentials and permissions.
3. **Reliability:** design idempotency, duplicate detection, bounded retries/backoff, timeouts, pagination, rate-limit handling, and dead-letter paths.
4. **Security:** use secret stores/environment variables, least privilege, payload redaction, webhook signature checks where supported, and restricted workflow editing.
5. **Test:** cover success, invalid input, duplicate event, partial failure, timeout, expired credentials, rate limits, outage, and replay/recovery.
6. **Operate:** log sanitized execution status, alert on failures, document runbooks, ownership, versioning, backup/export, rollback, and manual fallback.

**Release gate:** never claim deployment without confirmation; get approval before live messages, payments, deletions, or production writes.