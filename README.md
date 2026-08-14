# AI Skills Hub

Hub versionado de skills compartilhadas para Claude Code, Codex, Kimi Code,
Qwen e agentes da equipe.

## Estrutura

```text
.
├── skills/          # Fonte única das skills e dos LEARNINGS.md
├── scripts/         # Scripts pequenos de setup local
├── tools/           # Ferramentas compartilhadas usadas pelas skills
├── work/            # Workspace local de demandas (ignorado pelo Git)
├── AGENTS.md        # Regras para Codex
└── CLAUDE.md        # Regras para Claude Code
```

## O que pertence ao repositório

Este repositório versiona somente conteúdo reutilizável do hub:

- `skills/`: skills, referências, assets e scripts que fazem parte delas;
- `tools/`: ferramentas e scripts de orquestração compartilhados;
- `scripts/`: scripts de instalação, configuração e manutenção do próprio hub;
- documentação e configuração permanentes do repositório.

Todo arquivo criado ou recebido durante uma demanda **feita dentro deste
repositório** (manutenção, criação ou consolidação de skills do hub) deve
ficar em `work/`: entradas do usuário, apresentações, documentos, imagens
renderizadas, relatórios, rascunhos, arquivos temporários, dependências e
scripts específicos da tarefa. A pasta `work/` é local, está no `.gitignore`
e **não deve ser enviada ao GitHub**. Se uma solução criada durante uma
demanda se tornar reutilizável, extraia e revise somente a parte genérica
para `skills/`, `tools/` ou `scripts/`; não promova os artefatos da demanda.

Essa política de `work/` é exclusiva de tarefas cuja pasta de trabalho é este
hub. Quando uma skill daqui é usada a partir de outro projeto, os artefatos
seguem as convenções desse outro projeto, não a estrutura `work/` deste
repositório.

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
- `$env:USERPROFILE\.kimi-code\skills`
- `$env:USERPROFILE\.qwen\skills`

Ele não copia nem duplica skills: as ferramentas passam a ler diretamente a
pasta `skills/` deste repositório.

## Document Lab

O MVP em `tools/document-lab` inspeciona, renderiza e testa apresentações com
um contrato JSON estável. Ele usa Docker para garantir LibreOffice, Poppler,
fontes e dependências Python reproduzíveis, com fallback local explícito.

```powershell
cd tools\document-lab
.\scripts\document-lab.ps1 --json doctor
```

Consulte `tools/document-lab/README.md` para os comandos e o perfil de QA.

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
- Não versionar `work/`, dependências instaladas, pacotes `.zip`, caches,
  backups locais, credenciais ou resultados de demandas.
- Antes de enviar para o GitHub, confirme que `git status` não contém artefatos
  locais inesperados.
