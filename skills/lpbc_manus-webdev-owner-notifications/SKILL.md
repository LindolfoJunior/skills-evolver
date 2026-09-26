---
name: lpbc_manus-webdev-owner-notifications
description: Send operational alerts to a Manus WebDev project owner through the template's proprietary notification helper. Use only in Manus WebDev projects that expose notifyOwner or the corresponding protected system mutation.
---

# Manus WebDev Owner Notifications

Use this channel for owner-facing operational alerts, not end-user messaging. Outside Manus WebDev, choose and configure an explicit notification provider instead.

## Workflow

1. Confirm the event is authorized to notify the project owner.
2. Send a concise title and non-sensitive summary through the runtime-provided owner notification helper.
3. Treat the return value as delivery acceptance, not proof that the owner read the message.
4. On temporary failure, apply bounded retry/backoff or use an approved fallback channel.

## Controls

- Deduplicate events with an idempotency key.
- Rate-limit noisy sources and aggregate repeated alerts.
- Never include secrets, authentication tokens, complete personal records, or unnecessary user content.
- Sanitize untrusted content and cap title/body length.
- Log delivery metadata without copying sensitive message bodies.
- Define severity, retry, fallback, and escalation behavior explicitly.
