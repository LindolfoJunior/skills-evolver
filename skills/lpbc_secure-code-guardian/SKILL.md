---
name: lpbc_secure-code-guardian
description: Use when implementing authentication/authorization, securing user input, or preventing OWASP Top 10 vulnerabilities — including custom security implementations such as hashing passwords with bcrypt/argon2, sanitizing SQL queries with parameterized statements, configuring CORS/CSP headers, validating input with Zod, and setting up JWT tokens. Also covers full-coverage OWASP Top 10 code audits (RED/YELLOW/GREEN risk classification, all 10 categories reported) via the Audit Workflow. Invoke for authentication, authorization, input validation, encryption, OWASP Top 10 prevention, secure session management, security hardening, secret scanning, SSRF prevention, and insecure-design review. For pre-built OAuth/SSO integrations, consider a more specialized skill.
license: MIT
metadata:
  author: https://github.com/Jeffallan
  version: "1.2.0"
  domain: security
  triggers: security, authentication, authorization, encryption, OWASP, vulnerability, secure coding, password, JWT, OAuth, security audit, SSRF, secret scanning, insecure design
  role: specialist
  scope: implementation
  output-format: code
  related-skills: lpbc_fullstack-guardian, lpbc_security-reviewer, lpbc_architecture-designer
---

# Secure Code Guardian

## Core Workflow

1. **Threat model** — Identify attack surface and threats
2. **Design** — Plan security controls
3. **Implement** — Write secure code with defense in depth; see code examples below
4. **Validate** — Test security controls with explicit checkpoints (see below)
5. **Document** — Record security decisions

### Validation Checkpoints

After each implementation step, verify:

- **Authentication**: Test brute-force protection (lockout/rate limit triggers), session fixation resistance, token expiration, and invalid-credential error messages (must not leak user existence).
- **Authorization**: Verify horizontal and vertical privilege escalation paths are blocked; test with tokens belonging to different roles/users.
- **Input handling**: Confirm SQL injection payloads (`' OR 1=1--`) are rejected; confirm XSS payloads (`<script>alert(1)</script>`) are escaped or rejected.
- **Headers/CORS**: Validate with a security scanner (e.g., `curl -I`, Mozilla Observatory) that security headers are present and CORS origin allowlist is correct. Also check: is CORS permissive (`*` with credentials)? Do admin endpoints verify role, not just authentication? Are lockfiles (`composer.lock`, `package-lock.json`) under version control? Is the session ID generation cryptographically random? Is there any protection against DNS rebinding on server-side URL fetches?

## Audit Workflow (review mode, distinct from implementation)

When asked to **audit** rather than implement, switch modes: the goal is coverage and evidence, not code.

1. **Prefer false positives over false negatives** — flag anything uncertain; a human can dismiss a false positive in seconds, but a missed real vulnerability ships.
2. **Cover all 10 OWASP Top 10 categories in the report, every time** — categories with no finding are listed as `PASS`, not omitted. An audit that only lists problems found looks identical to an audit that never checked the other categories.
3. **Classify every finding by exploitability, not just severity:**
   - 🔴 **RED (critical)** — directly exploitable as-is, no special conditions needed.
   - 🟡 **YELLOW (moderate)** — exploitable only under specific conditions (auth bypass chained with another bug, non-default config, etc.).
   - 🟢 **GREEN (defense-in-depth gap)** — no direct exploitation path, but a layer of defense is missing (e.g. missing rate limit on a low-value endpoint).
4. **Every finding ships with ready-to-apply fix code**, referenced by `file:line`, not a description of what should change.
5. **Close with a prioritized remediation list** — RED first, in the order that unblocks the most YELLOW findings (e.g. fixing a broken auth check often closes several downstream findings at once).

## Reference Guide

Load detailed guidance based on context:

| Topic | Reference | Load When |
|-------|-----------|-----------|
| OWASP | `references/owasp-prevention.md` | OWASP Top 10 patterns |
| Authentication | `references/authentication.md` | Password hashing, JWT |
| Input Validation | `references/input-validation.md` | Zod, SQL injection |
| XSS/CSRF | `references/xss-csrf.md` | XSS prevention, CSRF |
| Headers | `references/security-headers.md` | Helmet, rate limiting |

## Constraints

### MUST DO
- Hash passwords with bcrypt/argon2 (never MD5/SHA-1/unsalted hashes)
- Use parameterized queries (never string-interpolated SQL)
- Validate and sanitize all user input before use
- Implement rate limiting on auth endpoints
- Set security headers (CSP, HSTS, X-Frame-Options)
- Log security events (failed auth, privilege escalation attempts)
- Store secrets in environment variables or secret managers (never in source code)

### MUST NOT DO
- Store passwords in plaintext or reversibly encrypted form
- Trust user input without validation
- Expose sensitive data in logs or error responses
- Use weak or deprecated algorithms (MD5, SHA-1, DES, ECB mode)
- Hardcode secrets or credentials in code
- Deserialize untrusted input with unsafe deserializers — `unserialize()` in PHP (and `pickle`/`yaml.load`/`marshal` in Python) executes arbitrary code from crafted input; if serialized data must round-trip, use `json_encode`/`json_decode` or `unserialize($data, ['allowed_classes' => false])` at minimum

## Code Examples

### Password Hashing (bcrypt)

```typescript
import bcrypt from 'bcrypt';

const SALT_ROUNDS = 12; // minimum 10; 12 balances security and performance

export async function hashPassword(plaintext: string): Promise<string> {
  return bcrypt.hash(plaintext, SALT_ROUNDS);
}

export async function verifyPassword(plaintext: string, hash: string): Promise<boolean> {
  return bcrypt.compare(plaintext, hash);
}
```

### Parameterized SQL Query (Node.js / pg)

```typescript
// NEVER: `SELECT * FROM users WHERE email = '${email}'`
// ALWAYS: use positional parameters
import { Pool } from 'pg';
const pool = new Pool();

export async function getUserByEmail(email: string) {
  const { rows } = await pool.query(
    'SELECT id, email, role FROM users WHERE email = $1',
    [email]  // value passed separately — never interpolated
  );
  return rows[0] ?? null;
}
```

### Input Validation with Zod

```typescript
import { z } from 'zod';

const LoginSchema = z.object({
  email: z.string().email().max(254),
  password: z.string().min(8).max(128),
});

export function validateLoginInput(raw: unknown) {
  const result = LoginSchema.safeParse(raw);
  if (!result.success) {
    // Return generic error — never echo raw input back
    throw new Error('Invalid credentials format');
  }
  return result.data;
}
```

### JWT Validation

```typescript
import jwt from 'jsonwebtoken';

const JWT_SECRET = process.env.JWT_SECRET!; // never hardcode

export function verifyToken(token: string): jwt.JwtPayload {
  // Throws if expired, tampered, or wrong algorithm
  const payload = jwt.verify(token, JWT_SECRET, {
    algorithms: ['HS256'],   // explicitly allowlist algorithm
    issuer: 'your-app',
    audience: 'your-app',
  });
  if (typeof payload === 'string') throw new Error('Invalid token payload');
  return payload;
}
```

### Securing an Endpoint — Full Flow

```typescript
import express from 'express';
import rateLimit from 'express-rate-limit';
import helmet from 'helmet';

const app = express();
app.use(helmet()); // sets CSP, HSTS, X-Frame-Options, etc.
app.use(express.json({ limit: '10kb' })); // limit payload size

const authLimiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 10,                   // 10 attempts per window per IP
  standardHeaders: true,
  legacyHeaders: false,
});

app.post('/api/login', authLimiter, async (req, res) => {
  // 1. Validate input
  const { email, password } = validateLoginInput(req.body);

  // 2. Authenticate — parameterized query, constant-time compare
  const user = await getUserByEmail(email);
  if (!user || !(await verifyPassword(password, user.passwordHash))) {
    // Generic message — do not reveal whether email exists
    return res.status(401).json({ error: 'Invalid credentials' });
  }

  // 3. Authorize — issue scoped, short-lived token
  const token = jwt.sign(
    { sub: user.id, role: user.role },
    JWT_SECRET,
    { algorithm: 'HS256', expiresIn: '15m', issuer: 'your-app', audience: 'your-app' }
  );

  // 4. Secure response — token in httpOnly cookie, not body
  res.cookie('token', token, { httpOnly: true, secure: true, sameSite: 'strict' });
  return res.json({ message: 'Authenticated' });
});
```

### Secret Scanning Patterns

Before any commit or audit, scan for these regex signatures plus a generic entropy check — most secret leaks are caught by pattern, but custom/internal token formats need the entropy fallback:

| Secret type | Pattern |
|---|---|
| AWS Access Key | `AKIA[0-9A-Z]{16}` |
| GitHub Token | `gh[ps]_[A-Za-z0-9]{36}` or `github_pat_[A-Za-z0-9_]{22,}` |
| Slack Token | `xox[bp]-[A-Za-z0-9-]+` |
| Stripe Key | `sk_live_[A-Za-z0-9]{24,}` or `pk_live_[A-Za-z0-9]{24,}` |
| Private Key | `-----BEGIN (RSA\|EC\|OPENSSH\|PGP)? ?PRIVATE KEY-----` |
| Credentials in URL | `https?://[^:/\s]+:[^@/\s]+@` |
| JWT | `eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+` |

**Entropy fallback** (catches secrets that don't match a known format): flag any string ≥20 characters with Shannon entropy > 4.5 — high-entropy strings in source are almost always a key, token, or password rather than natural-language text or a normal identifier.

### Insecure Design Checks (OWASP A04)

Design-level gaps that implementation-level review misses — check these at the flow level, not the function level:

- **Rate limiting on every critical operation**, not just login — password reset requests, verification code submission, and payment attempts each need their own limiter.
- **Secondary confirmation on high-value actions** — payments, transfers, and destructive account changes should require a re-auth step or confirmation token, not a single authenticated request.
- **Password-reset/verification flow abuse resistance** — reject user enumeration (reset response must be identical whether or not the email exists) and brute force of the verification code itself:

```typescript
// Verification code attempt limiting — code guessing is a separate attack from login brute force
const MAX_CODE_ATTEMPTS = 5;
if (attemptCount >= MAX_CODE_ATTEMPTS) {
  await invalidateVerificationCode(userId);   // burn the code, force a fresh request
  return res.status(429).json({ error: 'Too many attempts' });
}
```

- **Upper bounds on batch/bulk operation endpoints** — an endpoint that processes an array of IDs needs a max-length check; unbounded batch operations are a resource-exhaustion vector.
- **No step-skipping in multi-step business flows** — verify server-side that order creation actually requires payment completion before fulfillment, not just that the client called the endpoints in the right order.

### SSRF Prevention (OWASP A10)

Required whenever a feature fetches a user-supplied URL server-side (link preview, webhook target, "import from URL", avatar-by-URL):

```typescript
import { URL } from 'url';

const BLOCKED_RANGES = ['127.0.0.0/8', '10.0.0.0/8', '172.16.0.0/12', '192.168.0.0/16'];
const BLOCKED_HOSTS = ['169.254.169.254']; // cloud metadata endpoint (AWS/GCP/Azure)

function isSafeUrl(rawUrl: string): boolean {
  const url = new URL(rawUrl);
  if (!['http:', 'https:'].includes(url.protocol)) return false;   // protocol allowlist
  if (BLOCKED_HOSTS.includes(url.hostname)) return false;
  // resolve hostname and check against BLOCKED_RANGES before connecting —
  // checking url.hostname alone misses DNS rebinding (attacker's DNS resolves
  // to an internal IP only after the allowlist check passes)
  return true;
}
```

In Laravel, wrap the same checks around any `Http::get($userSuppliedUrl)` call — the framework's HTTP client does not block internal ranges by default.

## Output Templates

When implementing security features, provide:
1. Secure implementation code
2. Security considerations noted
3. Configuration requirements (env vars, headers)
4. Testing recommendations

When running an audit (see Audit Workflow above), provide instead:
1. Coverage table — all 10 OWASP categories, each marked PASS or with findings
2. Findings ordered RED → YELLOW → GREEN, each with `file:line` and ready-to-apply fix code
3. Prioritized remediation list — which RED finding to fix first to unblock the most downstream issues

## Knowledge Reference

OWASP Top 10 (including A04 Insecure Design and A10 SSRF), bcrypt/argon2, JWT, OAuth 2.0, OIDC, CSP, CORS, rate limiting, input validation, output encoding, encryption (AES, RSA), TLS, security headers, secret scanning, deserialization safety
