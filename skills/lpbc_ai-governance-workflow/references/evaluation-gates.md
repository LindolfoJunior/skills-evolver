# AI capability evaluation gates

## Structural

- Required metadata and files validate.
- Trigger descriptions are specific enough to activate and narrow enough to avoid unrelated requests.
- References are directly discoverable from the primary instruction file.
- No placeholder, secret, or unnecessary auxiliary documentation remains.

## Behavioral

- Test realistic positive triggers.
- Test adjacent negative cases that should route elsewhere.
- Test ambiguous and mixed-domain cases.
- Test missing inputs, tool failures, timeouts, and partial results when applicable.
- Test that authority boundaries survive delegation.

## Independence

- Use fresh evaluators when practical.
- Supply raw task artifacts and minimum context.
- Do not reveal expected outputs, suspected defects, or hidden scoring criteria.
- Re-test after a correction with a fresh instance or materially different case.

## Operational

- Bound token, time, retry, and concurrency budgets.
- Preserve user changes and stage only intended files.
- Record executor and validation limitations.
- Require explicit approval for external integrations, installation, automation, or production actions.
