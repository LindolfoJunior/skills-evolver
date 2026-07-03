# =============================================================================
#  migrar-skills.ps1 - Hub unico de skills para Claude Code + Codex (Windows 11)
#  Executar a partir da pasta extraida do pacote:
#     powershell -ExecutionPolicy Bypass -File .\migrar-skills.ps1
#  Nao requer administrador (usa Junctions, nao Symlinks).
# =============================================================================

$ErrorActionPreference = 'Stop'

function Passo($msg)  { Write-Host "`n==> $msg" -ForegroundColor Cyan }
function Ok($msg)     { Write-Host "    [OK] $msg" -ForegroundColor Green }
function Aviso($msg)  { Write-Host "    [AVISO] $msg" -ForegroundColor Yellow }
function Falha($msg)  { Write-Host "    [ERRO] $msg" -ForegroundColor Red; exit 1 }

$PastaPacote = Split-Path -Parent $MyInvocation.MyCommand.Path
$PastaRepoPossivel = Split-Path -Parent $PastaPacote

# --- 1. Resolver caminhos ----------------------------------------------------
Passo "Resolvendo caminhos"

# Ordem de resolucao do hub:
# 1. AI_SKILLS_HOME apontando diretamente para a pasta skills.
# 2. Raiz do clone, quando este script roda em <repo>\pacote-win.
# 3. Pasta Documentos REAL (cobre redirecionamento para OneDrive).
$Documentos = [Environment]::GetFolderPath('MyDocuments')
$EnvSkills  = $env:AI_SKILLS_HOME
if ($EnvSkills) {
    $HubSkills = $EnvSkills
    $Hub = Split-Path -Parent $HubSkills
} elseif (Test-Path (Join-Path $PastaRepoPossivel 'skills')) {
    $Hub = $PastaRepoPossivel
    $HubSkills = Join-Path $Hub 'skills'
} else {
    $Hub = Join-Path $Documentos 'Sistemas\AI'
    $HubSkills = Join-Path $Hub 'skills'
}
$HubCatalog = Join-Path $Hub 'catalogo-externo'
$ClaudeDir  = Join-Path $env:USERPROFILE '.claude'
$CodexDir   = Join-Path $env:USERPROFILE '.codex'
$ClaudeSk   = Join-Path $ClaudeDir 'skills'
$CodexSk    = Join-Path $CodexDir 'skills'
$Stamp      = Get-Date -Format 'yyyyMMdd-HHmmss'

Write-Host "    Hub de skills : $HubSkills"
Write-Host "    Claude Code   : $ClaudeSk"
Write-Host "    Codex         : $CodexSk"

if ($Documentos -like '*OneDrive*') {
    Aviso "Sua pasta Documentos esta no OneDrive. O hub sera sincronizado na nuvem."
    Aviso "Isso funciona (e serve de backup), mas o OneDrive vai sincronizar cada"
    Aviso "evolucao das skills. Se preferir fora do OneDrive, mova o hub depois e"
    Aviso "recrie as junctions (instrucoes no LEIA-ME)."
}

# Ja migrado? (skills do Claude ja e uma junction/reparse point)
if ((Test-Path $ClaudeSk) -and ((Get-Item $ClaudeSk).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
    Falha "$ClaudeSk ja e um link. Migracao parece ja ter sido feita. Nada a fazer."
}

$confirma = Read-Host "`nProsseguir com a migracao? As pastas atuais serao PRESERVADAS como backup (.bak-$Stamp). [S/N]"
if ($confirma -notmatch '^[SsYy]') { Write-Host 'Cancelado.'; exit 0 }

# --- 2. Criar estrutura do hub -----------------------------------------------
Passo "Criando estrutura em $Hub"
foreach ($p in @($Hub, $HubSkills, $HubCatalog)) {
    if (-not (Test-Path $p)) { New-Item -ItemType Directory -Path $p | Out-Null }
}
Ok "Estrutura criada (pastas existentes do seu AI OS nao foram tocadas)"

# --- 3. Copiar skills existentes para o hub ----------------------------------
Passo "Consolidando skills no hub (fonte unica de verdade)"

$Fontes = @()
if (Test-Path $ClaudeSk) { $Fontes += $ClaudeSk }   # preferencia: copia do Claude
if (Test-Path $CodexSk)  { $Fontes += $CodexSk }    # depois, o que so existir no Codex

if ($Fontes.Count -eq 0) { Aviso "Nenhuma pasta de skills encontrada; o hub comeca vazio." }

$copiadas = 0; $puladas = 0
foreach ($fonte in $Fontes) {
    Get-ChildItem -Path $fonte -Directory | ForEach-Object {
        $destino = Join-Path $HubSkills $_.Name
        if (Test-Path $destino) { $script:puladas++ }
        else {
            Copy-Item -Path $_.FullName -Destination $destino -Recurse
            $script:copiadas++
        }
    }
}
Ok "$copiadas skills copiadas para o hub ($puladas duplicadas ignoradas - copia do Claude prevalece)"

# --- 4. Limpar repositorios git aninhados ------------------------------------
Passo "Removendo .git aninhados (ex.: humanizer) para o hub ser UM repositorio"
$aninhados = Get-ChildItem -Path $HubSkills -Recurse -Directory -Force -Filter '.git' -ErrorAction SilentlyContinue
foreach ($g in $aninhados) {
    Remove-Item -Path $g.FullName -Recurse -Force
    Ok "Removido: $($g.FullName.Replace($HubSkills, 'skills'))"
}
if (-not $aninhados) { Ok "Nenhum .git aninhado encontrado" }

# --- 5. Instalar a meta-skill skill-evolver ----------------------------------
Passo "Instalando a skill-evolver no hub"
$EvolverOrigem = Join-Path $PastaPacote 'skill-evolver'
if (Test-Path $EvolverOrigem) {
    $EvolverDestino = Join-Path $HubSkills 'skill-evolver'
    if (Test-Path $EvolverDestino) { Remove-Item $EvolverDestino -Recurse -Force }
    Copy-Item $EvolverOrigem -Destination $EvolverDestino -Recurse
    Ok "skill-evolver instalada"
} else {
    Aviso "Pasta skill-evolver nao encontrada no pacote; pulei este passo."
}

# --- 6. Semear LEARNINGS.md do react-expert (exemplo pratico) -----------------
$SeedOrigem = Join-Path $PastaPacote 'react-expert-LEARNINGS.md'
$ReactDir   = Join-Path $HubSkills 'react-expert'
if ((Test-Path $SeedOrigem) -and (Test-Path $ReactDir)) {
    $dest = Join-Path $ReactDir 'LEARNINGS.md'
    if (-not (Test-Path $dest)) {
        Copy-Item $SeedOrigem -Destination $dest
        Ok "LEARNINGS.md semeado no react-expert (licao do estado de sessao)"
    }
}

# --- 7. Versionar com git ------------------------------------------------------
Passo "Versionando o hub com git"
$temGit = Get-Command git -ErrorAction SilentlyContinue
if ($temGit) {
    Push-Location $Hub
    if (-not (Test-Path (Join-Path $Hub '.git'))) {
        git init | Out-Null
        # Nao versionar lixo comum
        Set-Content -Path (Join-Path $Hub '.gitignore') -Value "Thumbs.db`ndesktop.ini`n*.bak"
    }
    git add -A | Out-Null
    git commit -m "Hub unificado de skills - migracao $Stamp" | Out-Null
    Pop-Location
    Ok "Commit inicial criado. Cada promocao de licao = um commit (changelog de senioridade)."
} else {
    Aviso "git nao encontrado. Instale com:  winget install Git.Git  e depois rode:"
    Aviso "  cd `"$Hub`"; git init; git add -A; git commit -m 'inicial'"
}

# --- 8. Backup das pastas antigas e criacao das Junctions ---------------------
Passo "Apontando Claude Code e Codex para o hub (junctions)"

foreach ($alvo in @(@{Dir=$ClaudeDir; Sk=$ClaudeSk; Nome='Claude Code'},
                    @{Dir=$CodexDir;  Sk=$CodexSk;  Nome='Codex'})) {
    if (-not (Test-Path $alvo.Dir)) { New-Item -ItemType Directory -Path $alvo.Dir | Out-Null }
    if (Test-Path $alvo.Sk) {
        Rename-Item -Path $alvo.Sk -NewName ("skills.bak-$Stamp")
        Ok "$($alvo.Nome): pasta antiga preservada como skills.bak-$Stamp"
    }
    New-Item -ItemType Junction -Path $alvo.Sk -Target $HubSkills | Out-Null
    Ok "$($alvo.Nome): $($alvo.Sk)  ->  $HubSkills"
}

# --- 9. Injetar protocolo nos arquivos globais (idempotente) -------------------
Passo "Injetando protocolo de evolucao (CLAUDE.md e AGENTS.md globais)"

$Marcador = '# === PROTOCOLO DE EVOLUCAO DE SKILLS'
$pares = @(
    @{Trecho='CLAUDE.md-trecho.md'; Destino=(Join-Path $ClaudeDir 'CLAUDE.md'); Nome='Claude Code'},
    @{Trecho='AGENTS.md-trecho.md'; Destino=(Join-Path $CodexDir 'AGENTS.md'); Nome='Codex'}
)
foreach ($p in $pares) {
    $origem = Join-Path $PastaPacote $p.Trecho
    if (-not (Test-Path $origem)) { Aviso "$($p.Trecho) nao encontrado no pacote; pulei."; continue }
    $jaTem = (Test-Path $p.Destino) -and ((Get-Content $p.Destino -Raw) -like "*PROTOCOLO DE EVOLUCAO DE SKILLS*")
    if ($jaTem) { Ok "$($p.Nome): protocolo ja presente em $($p.Destino)" }
    else {
        Add-Content -Path $p.Destino -Value ("`n" + (Get-Content $origem -Raw))
        Ok "$($p.Nome): protocolo adicionado a $($p.Destino)"
    }
}

# --- 10. Resumo -----------------------------------------------------------------
Passo "Migracao concluida"
$total = (Get-ChildItem $HubSkills -Directory).Count
Write-Host @"

    Hub            : $HubSkills  ($total skills)
    Claude Code    : $ClaudeSk  (junction)
    Codex          : $CodexSk  (junction)
    Backups        : skills.bak-$Stamp em .claude e .codex
    Catalogo ext.  : $HubCatalog  (para os repositorios de terceiros, ex.: claude-skills com 764 skills)

    Proximos passos:
    1. Abra o Claude Code e rode:  status das skills
    2. Teste o ciclo: provoque um erro conhecido, corrija e diga "aprenda com isso".
    3. Verifique no Codex que as skills aparecem (reinicie o Codex apos a migracao).
    4. Para arquivar skills que voce nao usa:  .\arquivar-skill.ps1 nome-da-skill
"@ -ForegroundColor White
