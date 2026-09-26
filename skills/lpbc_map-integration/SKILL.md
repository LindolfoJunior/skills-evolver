---
name: lpbc_map-integration
description: Design secure web and mobile map integrations for rendering maps, geocoding, directions, places, drawing, visualization, and spatial data. Use when choosing between client and server map APIs or integrating a managed map provider.
---

# Map Integration

Check the provider's current SDK, pricing, quota, authentication, attribution, and retention rules.

- Use client SDKs for interactive display, drawing, exploration, and viewport-dependent requests.
- Use a backend for secret-bearing APIs, bulk work, jobs, caching, protected logic, normalization, and persistence.
- Use a managed proxy only when the runtime explicitly provides and documents it; otherwise configure provider credentials normally.

Restrict browser keys by exact origins, enabled APIs, and quota. Restrict server keys by network or workload identity when supported. Never commit keys or expose server-only credentials.

Validate coordinates, addresses, place IDs, route options, and URLs. Minimize location collection, obtain consent where required, define retention, and avoid logging precise locations unnecessarily. Add rate limits, caching, retry/backoff, and spending alerts; never claim unlimited access.

Test loading, empty, permission-denied, quota, timeout, provider-failure, keyboard, screen-reader, reduced-motion, mobile-gesture, and invalid-location states.
