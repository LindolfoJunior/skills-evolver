# Learnings — lpbc_skill-installer
Nível: Júnior (0 regras promovidas) · Lições ativas: 2 · Última evolução: 2026-12-28

## Lições ativas

### L-001 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Sempre inspecionar `LinkType`/`Target` com `Get-Item` antes de copiar, mover ou
remover skills instaladas como junction/symlink, porque `Copy-Item` sobre
junction quebrada falha com DirectoryNotFoundException e deixa pastas vazias
aninhadas no destino; junction se remove com `rmdir`/`Remove-Item -Force` (sem
-Recurse), nunca como pasta comum.

### L-002 🟡 [hits: 1] [criada: 2026-12-28] [último hit: 2026-12-28]
Nunca passar lista para script PowerShell via `pwsh -File` (nem por vírgula,
nem por espaço): `-File` entrega tudo como string literal, o `ValidateSet`
recusa e um `-Clients a,b,c` falha na cara do usuário; usar
`pwsh -Command "& 'script.ps1' -Param a,b,c"`, que interpreta a lista. Em
script com `SupportsShouldProcess`, registrar o resultado **dentro** do
`if (ShouldProcess)`, senão o `-WhatIf` relata ação ("backed-up") que não
aconteceu.

## Arquivo
