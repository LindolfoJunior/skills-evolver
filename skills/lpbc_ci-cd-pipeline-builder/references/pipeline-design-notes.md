# Pipeline Design Notes — Pitfalls, Strategy, and Scaling

The advisory layer behind the ci-cd-pipeline-builder workflows: read this when
hardening a generated baseline, deciding between platforms, or reviewing a
pipeline before merge.

## Common Pitfalls

1. Copying a Node pipeline into Python/Go repos
2. Enabling deploy jobs before stable tests
3. Forgetting dependency cache keys
4. Running expensive matrix builds for every trivial branch
5. Missing branch protections around prod deploy jobs
6. Hardcoding secrets in YAML instead of CI secret stores
7. Pinning CI images/actions to `latest` instead of a SHA or exact tag — reproducibility breaks silently when the upstream tag moves

## Best Practices

1. Detect stack first, then generate pipeline.
2. Keep generated baseline under version control.
3. Add one optimization at a time (cache, matrix, split jobs).
4. Require green CI before deployment jobs.
5. Use protected environments for production credentials.
6. Regenerate pipeline when stack changes significantly.
7. Pin runner images, action versions, and tool versions to SHA or exact tags — never `latest`.
8. Prefer OIDC over long-lived cloud/registry secrets where the platform supports it.
9. **Build once, promote the same artifact** — build the deployable artifact (container image, package, bundle) exactly once, then promote that identical artifact through staging → production rather than rebuilding per environment. Rebuilding per environment risks subtle drift between what was tested and what ships.

## Security Checklist

- Never hardcode secrets in pipeline files; use the platform's secret store (GitHub Secrets / GitLab CI Variables).
- Audit third-party actions/images before adopting them; prefer official or verified publishers, and pin to a commit SHA.
- Enable dependency scanning (Dependabot, GitLab Dependency Scanning) and SAST where the platform offers it.
- Restrict who/what can trigger production deployment jobs.
- Rotate long-lived secrets on a regular cadence, and prefer short-lived OIDC tokens where possible.

## Caching Strategy by Ecosystem

| Ecosystem  | Cache Key                  | Cache Path                    |
|------------|-----------------------------|--------------------------------|
| Node (npm) | `package-lock.json`         | `~/.npm` or `node_modules/`    |
| Python     | `requirements.txt`          | `~/.cache/pip`                 |
| Go         | `go.sum`                    | `~/go/pkg/mod`                 |
| Java       | `build.gradle` / `pom.xml`  | `~/.gradle/caches` / `~/.m2`   |
| Rust       | `Cargo.lock`                | `~/.cargo` and `target/`       |

## Detection Heuristics

The stack detector prioritizes deterministic file signals over heuristics:

- Lockfiles determine package manager preference
- Language manifests determine runtime families
- Script commands (if present) drive lint/test/build commands
- Missing scripts trigger conservative placeholder commands

## Generation Strategy

Start with a minimal, reliable pipeline:

1. Checkout and setup runtime
2. Install dependencies with cache strategy
3. Run lint, test, build in separate steps
4. Publish artifacts only after passing checks

Then layer advanced behavior (matrix builds, security scans, deploy gates).

## Platform Decision Notes

- GitHub Actions for tight GitHub ecosystem integration
- GitLab CI for integrated SCM + CI in self-hosted environments
- Keep one canonical pipeline source per repo to reduce drift

## Validation Checklist

1. Generated YAML parses successfully.
2. All referenced commands exist in the repo.
3. Cache strategy matches package manager.
4. Required secrets are documented, not embedded.
5. Branch/protected-environment rules match org policy.

## Scaling Guidance

- Split long jobs by stage when runtime exceeds 10 minutes.
- Introduce test matrix only when compatibility truly requires it.
- Separate deploy jobs from CI jobs to keep feedback fast.
- Track pipeline duration and flakiness as first-class metrics.
