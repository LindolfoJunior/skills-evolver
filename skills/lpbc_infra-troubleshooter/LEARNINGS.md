# lpbc_infra-troubleshooter - LEARNINGS

Nível: Júnior
Lições ativas: 3
Última evolução: 2026-09-10

## Lições ativas

### L-001 — Ações heterogêneas em tarefas agendadas

- hits: 1
- Sempre verifique a existência de `Execute` ao inspecionar ações de tarefas agendadas, porque ações COM e outros tipos não expõem essa propriedade sob `Set-StrictMode`.

### L-002 — Preservar cargas de uso constante

- hits: 1
- Nunca inclua Teams, Docker Desktop ou Claude VM Service na desativação automática quando forem cargas de uso constante declaradas pelo usuário, porque sua disponibilidade no logon faz parte do fluxo de trabalho.

### L-003 — Falhas isoladas não interrompem manutenção em lote

- hits: 1
- Sempre trate alterações independentes de serviços, tarefas e inicialização por item, porque serviços protegidos podem negar acesso e não devem impedir o processamento dos demais alvos.

## Regras aprendidas (promovidas)

## Arquivo
