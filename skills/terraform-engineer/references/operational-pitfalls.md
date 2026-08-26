# Terraform Operational Pitfalls

Failure patterns confirmed in real deployments — provisioner races, database bootstrap gaps, and multi-environment collisions that don't surface until a second environment is created. Organized as: symptom → root cause → fix.

## Provisioner pitfalls

### Provisioner runs before cloud-init finishes

Symptom: `docker: not found`, or any command failing because a package cloud-init is still installing.

Root cause: Terraform's SSH connection succeeds as soon as sshd is up, which can be well before cloud-init's package-installation step finishes.

Fix: gate on cloud-init completion before running anything else:
```hcl
provisioner "remote-exec" {
  inline = [
    "cloud-init status --wait || true",
    "which docker || { echo 'FATAL: dependency not ready'; exit 1; }",
  ]
}
```

### `local-exec` file transfer breaks the provisioner's SSH connection

Symptom: `rsync: connection unexpectedly closed` during a `local-exec` step that also SSHes into the same host Terraform is provisioning.

Root cause: Terraform keeps its own SSH connection to the host open across a resource's provisioners; a `local-exec` step that opens a second SSH/rsync connection to that same host can get rejected.

Fix: never shell out to rsync/scp against the same host from `local-exec`. Archive locally, then use the built-in `file` provisioner + `remote-exec` to unpack:
```hcl
provisioner "local-exec" {
  command = "tar czf /tmp/src.tar.gz --exclude=node_modules --exclude=.git -C ${path.module}/../../.. myproject"
}
provisioner "file" {
  source      = "/tmp/src.tar.gz"
  destination = "/tmp/src.tar.gz"
}
provisioner "remote-exec" {
  inline = ["tar xzf /tmp/src.tar.gz -C /data/ && rm -f /tmp/src.tar.gz"]
}
```
Note: BSD tar (macOS) requires `--exclude` to precede the source argument; GNU tar does not care about order.

### cloud-init hangs on package install

Symptom: `cloud-init status` reports "running" indefinitely.

Root cause: `apt-get -y` does not suppress `debconf` interactive prompts for every package — install blocks waiting on a TTY that never responds. Common offenders: `iptables-persistent`, `postfix`, `mysql-server`, `wireshark-common`.

Fix: preseed debconf answers before installing:
```yaml
- |
    echo iptables-persistent iptables-persistent/autosave_v4 boolean true | debconf-set-selections
    echo iptables-persistent iptables-persistent/autosave_v6 boolean true | debconf-set-selections
    DEBIAN_FRONTEND=noninteractive apt-get install -y iptables-persistent
```

### Container stuck `Restarting`: volume permission mismatch

Symptom: `EACCES: permission denied` in container logs immediately after `docker compose up`.

Root cause: host-mounted volume directories are root-owned by default; the container process runs as a non-root UID.

Fix: create and `chown` the directories to the UID the image actually runs as (check `USER` / `adduser ... -u` in the Dockerfile) before starting the container:
```bash
mkdir -p /data/myapp/data /data/myapp/logs
chown -R 1001:1001 /data/myapp/data /data/myapp/logs
```

### Provisioner fails with no diagnostic output

Symptom: `remote-exec` fails but the log shows nothing about *why*.

Root cause: `set -e` aborts the script at the first non-zero exit, before later diagnostic commands (`docker logs`, `docker ps`) get a chance to run.

Fix: use `set -u` without `-e`, and put one explicit verification gate at the end so diagnostics always print first:
```hcl
provisioner "remote-exec" {
  inline = [
    "set -u",
    "docker compose up -d",
    "sleep 15",
    "docker logs myapp --tail 20 2>&1 || true",
    "docker ps --format 'table {{.Names}}\\t{{.Status}}' || true",
    "docker ps --filter name=myapp --format '{{.Status}}' | grep -q healthy || exit 1",
  ]
}
```

### Container `Restarting`: database tables missing

Symptom: an app container loops on startup because expected tables don't exist, even though the database engine itself is healthy.

Root cause: PostgreSQL-style `docker-entrypoint-initdb.d` init scripts only run the very first time the container starts against an empty data directory. A provisioner that assumes migrations "just run" on every deploy silently skips them on any host that already has data.

Fix: create the database and run migrations explicitly and idempotently in the provisioner — never rely on image-level init hooks alone:
```bash
docker exec pg psql -U postgres -tc "SELECT 1 FROM pg_database WHERE datname='mydb'" | grep -q 1 \
  || docker exec pg psql -U postgres -c "CREATE DATABASE mydb;"

for f in migrations/*.sql; do
  VER=$(basename $f)
  APPLIED=$($PSQL -tAc "SELECT 1 FROM schema_migrations WHERE version='$VER'" | tr -d ' ')
  [ "$APPLIED" = "1" ] && continue
  { echo 'BEGIN;'; cat $f; echo 'COMMIT;'; } | $PSQL
  $PSQL -tAc "INSERT INTO schema_migrations(version) VALUES ('$VER') ON CONFLICT DO NOTHING"
done
```

### Image build ignores a command-line env var override

Symptom: `VAR=x docker compose build` silently doesn't apply `VAR` to the build.

Root cause: Compose interpolates build args from its `.env` file, not from the invoking shell's environment — a shell-prefixed override is ignored for compose variable interpolation.

Fix: write the override into `.env` before building instead of prefixing the command:
```bash
grep -q MY_BUILD_FLAG .env || echo 'MY_BUILD_FLAG=disabled' >> .env
docker compose build
```

### App seed/init data never updates after first boot

Symptom: a redirect URI, default config value, or other bootstrap setting still points at the wrong environment (e.g. a production domain) even after redeploying to staging.

Root cause: some applications only apply their seed/init data (default users, OAuth client redirect URIs, initial config) the first time they create their database — not on every restart or redeploy against an existing database.

Fix: don't assume redeploying an app resets its seed data. If environment-specific values are baked into seed data, add an explicit follow-up step (SQL update, config API call) that corrects them post-deploy instead of relying on re-init:
```bash
$PSQL -c "UPDATE some_config_table SET redirect_uri = REPLACE(redirect_uri,
  'prod.example.com', 'staging.example.com')
  WHERE redirect_uri LIKE '%prod.example.com%'
  AND redirect_uri NOT LIKE '%staging.example.com%';"
```

### A fresh environment fails where production "just works"

Symptom: certificate issuance or an external API call succeeds in production but fails immediately in a freshly created environment with an auth/format error.

Root cause: production has accumulated implicit state (a cached certificate, a previously-issued token) that masks a config/credential problem which only surfaces on a cold start — often because the configured credential is the wrong *type* for what the tool expects (e.g. a broad/legacy key where a scoped, prefixed token is required). Production never re-authenticates from scratch, so the mismatch never gets exercised until a new environment does.

Fix: validate credential type/format as part of pre-deploy validation (see below), and don't treat "it works in production" as proof a fresh environment will work — test the same flow against a genuinely new account/environment before trusting it.

### Config that works in production but not in a new environment: hardcoded domain

Symptom: a new environment's reverse-proxy/gateway loads config meant for a different domain and tries to route or issue certificates for a hostname it doesn't own.

Root cause: literal domain names hardcoded in a proxy config template or compose file instead of being parameterized.

Fix: parameterize every domain through an environment variable with a fail-fast default, so a missing variable errors immediately instead of silently falling back to a hardcoded value:
```yaml
# WRONG
- APP_URL=https://myapp.example.com

# RIGHT
- APP_URL=${APP_URL:?APP_URL is required}
```
The proxy config template should read the same variable at startup rather than embedding the literal domain.

## Multi-environment isolation

Before standing up a second environment (staging, lab, etc.) alongside production in the same account, check for hardcoded or implicitly-unique names. This is distinct from Terraform *state* isolation (separate backend prefixes/workspaces) — it's about actual cloud resource names/identities colliding.

**Resources that are globally or account/region-unique by name** (apply fails outright if reused across environments): SSH key pairs, log/monitoring service "projects," alert contact groups, and similar one-per-account resources. Namespace every such name with the environment, e.g. `"${var.environment}-deploy"`, `"${var.environment}-logs"`.

**DNS record duplication trap**: two environments each creating a DNS record for the same name in the same zone don't fail — each gets its own independent record ID, so the zone ends up with two records for one name, and DNS round-robins between them, silently sending a fraction of production traffic to the other environment. Fix with one of:
- Subdomain isolation — only production owns the root/apex name; other environments get `staging.example.com`, etc.
- Separate DNS zones per environment.
- Only one environment manages DNS at all; others are reached by IP or internal routing only.

Before destroying an environment, diff DNS record IDs between environments to confirm you're not about to delete a record another environment depends on:
```bash
terraform state show 'some_dns_record.app["root"]' | grep "^id"
```

**Snapshot/image cross-contamination**: an unfiltered data source that lists all snapshots/images in the account returns entries from every environment, not just the current one. A new environment can silently inherit an old, oversized snapshot from a different environment and fail to provision. Gate the lookup behind a variable and a `locals` conditional, rather than adding `count` to the data source itself:
```hcl
locals {
  latest_snapshot_id = var.enable_snapshot_recovery && length(local.available_snapshots) > 0
    ? local.available_snapshots[0].id : null
}
```
Do not add `count` directly to a data source to make it conditional — that changes the data source's state address and produces drift on the next plan.

## Pre-deploy validation

Run a validation script before `terraform apply` to catch configuration errors locally instead of discovering them mid-deploy. This pays off most the first time a config is applied to a brand-new environment, where every implicit assumption baked into "it works in production" gets tested at once.

Checks worth scripting:
1. `terraform validate` — syntax.
2. No hardcoded domains left in proxy/gateway config templates or compose files.
3. Every required env var referenced by `${VAR:?required}` actually has a value set.
4. External API credentials are the expected type/format, not just "present."
5. DNS records exist and resolve for every hostname the deploy will serve.
6. Any issuer/callback URL config matches the subdomain pattern the app expects, not just its root domain.
7. Required local files (SSH private key, etc.) exist before the run starts.

Wire it into the deploy entrypoint so it can't be skipped:
```makefile
plan: pre-deploy
	cd $(ENV_DIR) && terraform plan -out=tfplan
pre-deploy:
	@./scripts/validate-env.sh $(ENV)
```

The alternative — deploy, SSH in to debug, fix, re-apply, repeat — costs several minutes per cycle and commonly repeats many times over for a single new-environment rollout; a pre-deploy script catches most of it in seconds, locally.

## Zero-to-deployment checklist

A fresh instance with an empty data disk exposes every implicit dependency production has silently relied on. Before trusting a provisioner pipeline against a brand-new host, confirm:

- **Directories exist before file provisioners run** — `mkdir -p` the target paths in cloud-init; the `file` provisioner fails if its destination directory is missing.
- **Databases are created explicitly** — don't rely on image-level init-on-empty-datadir behavior once the instance might be reused or the data dir isn't guaranteed empty.
- **Migrations are tracked and idempotent** — a `schema_migrations`-style table so re-running the provisioner is safe.
- **Provisioner/resource ordering is explicit** — add `depends_on` between resources that share a network or must start in sequence; Terraform parallelizes resources by default.
- **Memory headroom during builds** — building images while many containers already run can OOM small instances; stop non-critical containers for the duration of the build, then restart them.
- **Every domain is parameterized** — no literal hostnames in proxy config or compose files.
- **Credential types are verified, not just presence** — a present-but-wrong-type credential can pass a naive "is it set" check and still fail at request time.
- **Environment-specific `.env` values are excluded from generic file sync** — when syncing a repo to a remote host, exclude `.env`/`.env.*` from the transfer so a stray environment file doesn't overwrite the target's own config.
