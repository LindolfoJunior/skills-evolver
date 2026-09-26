---
name: lpbc_oauth-redirect-security
description: Design or review OAuth 2.0 authorization-code redirect flows, PKCE, state validation, callback handling, return URLs, invitation links, and magic links. Use when an application must construct browser origins or safely return users after authentication.
---

# OAuth Redirect Security

Use current provider documentation and registered redirect URI rules as the authority.

1. Register exact HTTPS callback URIs; reject wildcard hosts unless the provider documents a constrained mechanism.
2. Use Authorization Code with PKCE. Bind a high-entropy verifier and one-time state to the browser session.
3. Compare state before code exchange and reject missing, malformed, expired, mismatched, or replayed values.
4. Use secure, short-lived cookies with appropriate `Secure`, `HttpOnly`, `SameSite`, and path settings.
5. Redeem codes on the backend when a secret is involved; never ship client secrets to browsers or mobile bundles.
6. Rotate tokens and redact codes and tokens from logs.

Treat browser-reported origins as untrusted. Normalize and compare scheme, host, and port against an exact server-side allowlist. Reject credentials, fragments, encoded host confusion, non-HTTPS production origins, and unapproved subdomains.

Redirect after callback only to a fixed internal path or allowlisted relative path. Never use an arbitrary URL from state, query input, request headers, `Origin`, `Referer`, or `Host`.

Test state mismatch, replay, malformed encoding, lookalike hosts, encoded slashes, blocked cookies, concurrent logins, expired codes, PKCE mismatch, and log redaction.
