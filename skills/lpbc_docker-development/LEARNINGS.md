# lpbc_docker-development - LEARNINGS

Nível: Júnior
Lições ativas: 5
Última evolução: 2026-08-05

## Lições ativas

- id: L-001
  hits: 1
  last_seen: 2026-07-03
  rule: "Sempre gerencie ciclo de vida e lock do Xvfb em entrypoints de containers com browser headed, porque docker compose restart pode deixar /tmp/.X*-lock e quebrar o restart."

- id: L-002
  hits: 1
  last_seen: 2026-07-06
  rule: "Sempre validar build/lint/smoke dentro dos containers quando o projeto tiver Compose, porque o ambiente local pode divergir do runtime usado em produção."

- id: L-003
  hits: 2
  last_seen: 2026-08-05
  rule: "Sempre direcione caches e fixtures de teste ao volume de saída e valide sintaxe em memória quando o workspace for somente leitura, porque compileall e pytest tentam gravar no código-fonte."

- id: L-004
  hits: 1
  last_seen: 2026-08-05
  rule: "Sempre desative binding posicional em wrappers PowerShell que combinam opções array com ValueFromRemainingArguments, porque o comando pode ser capturado como valor de uma opção."

- id: L-005
  hits: 1
  last_seen: 2026-08-05
  rule: "Sempre valide se overrides de executável por variável de ambiente ainda resolvem antes de invocá-los, porque ambientes persistentes podem apontar para runtimes removidos."

## Regras aprendidas (promovidas)

## Arquivo
