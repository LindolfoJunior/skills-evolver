# Learnings — lpbc_infra-troubleshooter
Nível: Júnior (0 regras promovidas) · Lições ativas: 5 · Última evolução: 2026-12-28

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

### L-004 — Arquivo travado indica processo vivo, não lixo

- hits: 1
- Nunca classifique uma pasta como legado descartável quando seus arquivos retornam "acesso negado" ou "em uso por outro processo"; verifique com Get-Process o binário em execução e a ausência de outra instalação antes de recomendar exclusão.

### L-005 — Migração não garante parada de escritas

- hits: 1
- Sempre cheque timestamps recentes ao avaliar pasta migrada, porque a pasta antiga pode continuar recebendo sessões por semanas; nesse caso arquive (zip) antes de remover, nunca apague direto.

## Arquivo
