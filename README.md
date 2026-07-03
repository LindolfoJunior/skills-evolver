# AI Skills Hub

Hub versionado de skills compartilhadas para Claude Code, Codex e agentes da
equipe.

## Estrutura

```text
.
├── skills/          # Fonte única das skills e dos LEARNINGS.md
├── scripts/         # Scripts pequenos de setup local
├── AGENTS.md        # Regras para Codex
└── CLAUDE.md        # Regras para Claude Code
```

## Instalação recomendada

1. Clone este repositório em qualquer pasta.
2. Opcionalmente defina `AI_SKILLS_HOME` apontando para a pasta `skills` do
   clone.
3. No Windows, execute o instalador local para apontar Claude Code e Codex para
   este hub:

```powershell
cd caminho\do\clone
powershell -ExecutionPolicy Bypass -File .\scripts\setup-windows.ps1
```

O script cria junctions em:

- `$env:USERPROFILE\.claude\skills`
- `$env:USERPROFILE\.codex\skills`

Ele não copia nem duplica skills: as ferramentas passam a ler diretamente a
pasta `skills/` deste repositório.

## Status das skills

Use este comando para resolver o hub de forma portável:

```powershell
$RepoRoot = git rev-parse --show-toplevel 2>$null
$SkillsRoot = if ($env:AI_SKILLS_HOME) { $env:AI_SKILLS_HOME } elseif ($RepoRoot -and (Test-Path (Join-Path $RepoRoot 'skills'))) { Join-Path $RepoRoot 'skills' } elseif (Test-Path (Join-Path (Get-Location) 'skills')) { Join-Path (Get-Location) 'skills' } else { Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Sistemas\AI\skills' }
Get-ChildItem -Path (Join-Path $SkillsRoot '*\LEARNINGS.md')
```

Para cada `LEARNINGS.md`, leia a linha que começa com `Nível:` e reporte nível,
lições ativas e última evolução.

## Fluxo de colaboração

- Alterações em `SKILL.md` e `LEARNINGS.md` devem ser pequenas e revisáveis.
- Após registrar ou promover uma lição, faça commit em en-US.
- Não versionar pacotes `.zip`, backups locais ou credenciais.
- Antes de enviar para o GitHub, confirme que `git status` não contém artefatos
  locais inesperados.
