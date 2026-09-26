# Risk policy

## Levels

- `low`: reversible, local, bounded, and readily verifiable.
- `medium`: several artifacts or dependencies, meaningful rework, or non-sensitive external information.
- `high`: production systems, personal or confidential data, contracts, legal conclusions, financial consequences, or external communication.
- `critical`: destructive or irreversible actions, credentials, payment, legal filing, binding signature, production release, or material rights and deadlines.

## Human gates

Require explicit human approval before:

- sending, publishing, signing, filing, or protocoling a document;
- deploying or changing production;
- deleting material data or history;
- making payments or binding commitments;
- relying on a legal deadline, strategy, or consequential legal conclusion;
- exposing credentials, personal data, or confidential information.

Human review does not replace source verification, deterministic checks, or artifact validation.
