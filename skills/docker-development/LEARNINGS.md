# docker-development - LEARNINGS

Nível: Júnior
Lições ativas: 2
Última evolução: 2026-07-06

## Lições ativas

- id: L-001
  hits: 1
  last_seen: 2026-07-03
  rule: "Sempre gerencie ciclo de vida e lock do Xvfb em entrypoints de containers com browser headed, porque docker compose restart pode deixar /tmp/.X*-lock e quebrar o restart."

- id: L-002
  hits: 1
  last_seen: 2026-07-06
  rule: "Sempre validar build/lint/smoke dentro dos containers quando o projeto tiver Compose, porque o ambiente local pode divergir do runtime usado em produção."

## Regras aprendidas (promovidas)

## Arquivo
