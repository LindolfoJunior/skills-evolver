---
name: lpbc_manus-api
description: Integrate applications and coding agents with the Manus API v2 for tasks, projects, files, webhooks, structured output, agents, connectors, OAuth2, and website operations. Use when building or reviewing a Manus API integration; verify endpoint details against the live official documentation before implementation.
---

# Manus API

Use the live [Manus API v2 documentation](https://open.manus.ai/docs/v2/introduction) as the authority. Treat bundled examples and remembered schemas as orientation only.

## Workflow

1. Identify the required resource and whether the caller acts for itself or another user.
2. Confirm authentication, scopes, request/response schemas, limits, and errors in the smallest relevant official v2 page.
3. Use an API key for the user's server-side integration. Use OAuth2 with PKCE for delegated access. Never embed secrets in client code.
4. Request least privilege. Store credentials in a secrets manager or environment variable and redact logs.
5. Prefer webhooks for production events. Verify signatures from the raw body using the documented public-key procedure, bind events to expected tasks/accounts, and handle duplicates and reordering.
6. Poll with bounded exponential backoff and jitter. After an ambiguous creation timeout, do not retry blindly unless idempotency is documented.
7. Validate structured output before use and treat generated files, URLs, and messages as untrusted.
8. Require explicit approval before confirming externally visible or destructive agent actions.

## Baseline

- Base URL: `https://api.manus.ai`.
- API-key header: `x-manus-api-key`.
- OAuth header: `Authorization: Bearer <access_token>`.
- Use API v2 for new work and treat v1 as legacy.

Recheck these details before generating production code.

## Safety

- Never expose credentials in prompts, URLs, commands, examples, logs, or files.
- Verify redirect URIs exactly; use `state` and PKCE; rotate and revoke compromised credentials.
- Distinguish completion from a task waiting for user input or confirmation.
- Never claim an endpoint, scope, enum, quota, or model exists without checking the live v2 reference.
