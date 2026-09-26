# REST API and automation

OPNsense exposes a full REST API covering essentially everything the GUI can do.
This is the largest practical advantage over pfSense, and it changes the
economics of a rebuild: loading 74 aliases by hand is a day's work and a source
of typos; loading them from a script is minutes and repeatable.

## Safety first

API credentials grant **full configuration access**. Everything below assumes
authorised work on systems the user controls.

- **Read before you write.** Every module has `search`/`get` endpoints; use them
  to confirm your understanding before any `set`/`add`.
- **Changes are two-phase**: a `set`/`add` writes to the pending configuration,
  and a separate `reconfigure`/`apply` activates it. Nothing takes effect until
  you apply — which is a safety feature, and also why "I posted the rule and
  nothing happened" happens.
- **Confirm before mutating a production firewall.** Bulk operations are exactly
  as good at bulk mistakes.
- **Never commit keys.** Treat an exported API key as a credential; rotate it if
  it leaves controlled hands.
- Prefer a **dedicated API user** with only the privileges the task needs, not
  the root account.

## Credentials

Created per user under **System → Access → Users → API keys**. Downloading
generates a key/secret pair; the secret is shown once. Authentication is HTTP
Basic with key as username and secret as password.

## Shape of the API

```
https://<firewall>/api/<module>/<controller>/<command>[/<uuid>]
```

`GET` for reads, `POST` with JSON for writes. Examples of the pattern:

| Purpose | Endpoint |
|---|---|
| List aliases | `GET /api/firewall/alias/searchItem` |
| Get one alias | `GET /api/firewall/alias/getItem/<uuid>` |
| Add an alias | `POST /api/firewall/alias/addItem` |
| Update an alias | `POST /api/firewall/alias/setItem/<uuid>` |
| Apply alias changes | `POST /api/firewall/alias/reconfigure` |
| Filter rules (MVC) | `/api/firewall/filter/...` |
| Unbound | `/api/unbound/settings/...` |
| Kea DHCP | `/api/kea/dhcpv4/...` |
| WireGuard | `/api/wireguard/...` |
| Firmware status | `GET /api/core/firmware/status` |
| Backup the config | `GET /api/core/backup/download/this` |

Endpoint names track the MVC modules and therefore **change as pages migrate**
between releases. Verify against the installed version's API documentation rather
than trusting an endpoint from an older example — and when writing a script that
must last, have it fail loudly on an unexpected response rather than silently
skipping.

## Discovering endpoints

The GUI is the API. Open the browser's developer tools, perform the action once
by hand, and read the request it issues — path, payload shape and field names.
This is faster and more reliable than guessing, and it shows you the exact JSON
structure the module expects, including the nested `{"alias": {...}}` wrapping
that most `addItem` calls use.

## Practical patterns

### Bulk-loading aliases during a migration

The highest-value use. Take the alias inventory from the pfSense audit, map each
to an OPNsense alias type, and post them in a loop, then `reconfigure` once at
the end. Keep the source list in version control — it becomes the documented
definition of your network vocabulary, which is worth more than the time saved.

### Config backup on a schedule

`GET /api/core/backup/download/this` returns the full `config.xml`. Pulling it
nightly into a git repository gives you a diffable history of every change, with
authorship from the revision element. Remember the file is a credential store —
the repository must be private and access-controlled.

### Driving alias contents from outside

An alias of type **External** is designed to be filled programmatically. This is
how you integrate a threat feed or an automation system without granting
rule-editing rights: the external system updates the alias contents, and the
rules referencing it never change. It is a much safer integration boundary than
letting automation write rules.

### Checking state without logging in

`/api/core/firmware/status`, gateway status, CARP status and service status are
all readable. A small script polling those covers the monitoring gaps that
matter — pending updates, a node unexpectedly master, a service stopped.

## Configuration as code

You can drive most of a firewall from scripts, and for repeated deployments that
is worth doing. Two cautions:

- The API is **not declarative**. There is no built-in reconciliation: your
  script must handle "already exists" and drift itself, usually by searching
  before adding and comparing before setting.
- A partially-scripted firewall where some objects are managed and others are
  hand-edited is worse than either extreme, because nobody knows which is which.
  Draw the boundary explicitly — for example, aliases and blocklists managed by
  script, rules managed by hand — and write it down.

Community Ansible collections and Terraform providers exist and wrap this API.
They can help, and they lag the platform's endpoint changes; verify support for
your version before depending on one.
