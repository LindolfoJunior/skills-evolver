# Learnings — lpbc_php-pro
Nível: Júnior (0 regras promovidas) · Lições ativas: 4 · Última evolução: 2026-12-04

## Lições ativas

- id: L-001
  origem: windows-batch-root-trailing-backslash
  hits: 1
  regra: When a Windows batch file passes `%~dp0` inside a quoted `--option=value`, append `.` or remove the trailing backslash so argument parsing cannot consume the closing quote.

- id: L-002
  origem: xml-schema-version-fallbacks
  hits: 2
  regra: When mapping versioned fiscal XML, support known alternate XPath locations and preserve whether a tax total is monetary (`v*`) or percentage-based (`p*`) instead of assuming one schema variant.

- id: L-003
  origem: retry-only-idempotent-http-operations
  hits: 1
  regra: Retry transient cURL/TLS failures with bounded backoff only for idempotent requests; never automatically retry fiscal emission or event POSTs because the remote operation may already have succeeded.

- id: L-004
  origem: validate-client-certificate-validity-before-network
  hits: 1
  regra: Parse client-certificate validity dates immediately after loading PFX/PEM and fail with the effective or expiry date before diagnosing downstream TLS errors.

## Arquivo
