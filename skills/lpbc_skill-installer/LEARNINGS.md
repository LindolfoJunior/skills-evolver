# Learnings — lpbc_skill-installer
Nível: Júnior (0 regras promovidas) · Lições ativas: 1 · Última evolução: 2026-12-28

## Lições ativas

### L-001 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Sempre inspecionar `LinkType`/`Target` com `Get-Item` antes de copiar, mover ou
remover skills instaladas como junction/symlink, porque `Copy-Item` sobre
junction quebrada falha com DirectoryNotFoundException e deixa pastas vazias
aninhadas no destino; junction se remove com `rmdir`/`Remove-Item -Force` (sem
-Recurse), nunca como pasta comum.

## Arquivo
