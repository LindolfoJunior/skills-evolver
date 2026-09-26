---
name: lpbc_manus-webdev-data-api
description: Use the proprietary Manus WebDev API Hub to discover and access managed external data sources in Manus full-stack or mobile projects. Use only when the current Manus WebDev runtime exposes the API Hub and its discovery tools.
---

# Manus WebDev Data API

Use this adapter only inside Manus WebDev. For other platforms, use the provider's documented API and normal credential-management practices.

## Workflow

1. Define the required data, freshness, jurisdiction, and expected volume.
2. Search the Manus API Hub with the runtime's API discovery capability.
3. Inspect the selected source's schema, coverage, quotas, freshness, licensing, and attribution requirements.
4. Prefer a suitable managed source over adding a new credential-bearing integration.
5. If no source is suitable, explain the gap and design a normal external API integration; do not invent an endpoint or claim keyless access.
6. Validate returned data and treat it as untrusted. Verify important facts against primary sources.

## Safety

- Do not expose internal proxy credentials or managed service tokens.
- Minimize personal data and comply with the upstream source's terms and retention rules.
- Add caching, rate limiting, timeout, retry/backoff, and cost controls appropriate to the use case.
- Fail clearly when the API Hub is unavailable rather than silently switching providers.
