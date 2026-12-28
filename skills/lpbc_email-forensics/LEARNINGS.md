# Learnings — lpbc_email-forensics
Nível: Júnior (0 regras promovidas) · Lições ativas: 2 · Última evolução: 2026-07-30

> Última evolução (2026-07-30): prefixos locais de arquivos separados da identidade probatória

## Lições ativas

### L-001 — Preservar o nome literal da skill no prompt

- Regra: Sempre escapar ou escrever via patch o `$skill-name` em `default_prompt` quando o gerador for chamado pelo PowerShell, porque a expansão de variável pode corromper o gatilho.
- hits: 1
- última ocorrência: 2026-07-30

### L-002 — Separar nome local de identidade probatória

- Regra: Nunca incorporar prefixos locais de organização de arquivos à identificação dos documentos ou evidências, porque esses prefixos podem não integrar o nome original nem o conteúdo probatório.
- hits: 1
- última ocorrência: 2026-07-30

## Arquivo

Nenhuma.
