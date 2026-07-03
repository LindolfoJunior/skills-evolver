# =============================================================================
#  arquivar-skill.ps1 - move skills entre ativas e arquivadas no hub
#  Uso:
#     .\arquivar-skill.ps1 nome-da-skill            # arquiva (sai do contexto)
#     .\arquivar-skill.ps1 nome-da-skill -Reativar  # traz de volta
#     .\arquivar-skill.ps1 -Listar                  # mostra ativas x arquivadas
#  Arquivar reduz o custo de tokens: so as skills ATIVAS tem seus metadados
#  carregados em toda sessao do Claude Code e do Codex.
# =============================================================================
param(
    [Parameter(Position=0)] [string]$Nome,
    [switch]$Reativar,
    [switch]$Listar
)
$ErrorActionPreference = 'Stop'

$Documentos = [Environment]::GetFolderPath('MyDocuments')
$Hub        = Join-Path $Documentos 'Sistemas\AI'
$Ativas     = Join-Path $Hub 'skills'
$Arquivadas = Join-Path $Hub 'skills-arquivadas'
if (-not (Test-Path $Arquivadas)) { New-Item -ItemType Directory -Path $Arquivadas | Out-Null }

if ($Listar -or -not $Nome) {
    $a = (Get-ChildItem $Ativas -Directory -ErrorAction SilentlyContinue).Count
    $q = Get-ChildItem $Arquivadas -Directory -ErrorAction SilentlyContinue
    Write-Host "Ativas: $a skills em $Ativas" -ForegroundColor Green
    Write-Host "Arquivadas: $($q.Count) skills em $Arquivadas" -ForegroundColor Yellow
    if ($q) { $q.Name | Sort-Object | ForEach-Object { "  - $_" } }
    exit 0
}

if ($Reativar) { $De = Join-Path $Arquivadas $Nome; $Para = Join-Path $Ativas $Nome; $acao = 'reativada' }
else           { $De = Join-Path $Ativas $Nome;     $Para = Join-Path $Arquivadas $Nome; $acao = 'arquivada' }

if (-not (Test-Path $De))  { Write-Host "Skill '$Nome' nao encontrada em $De" -ForegroundColor Red; exit 1 }
if (Test-Path $Para)       { Write-Host "Ja existe '$Nome' no destino." -ForegroundColor Red; exit 1 }

Move-Item -Path $De -Destination $Para
Write-Host "Skill '$Nome' $acao. As junctions do Claude Code e do Codex refletem na hora." -ForegroundColor Green

# Commit automatico se o hub for um repositorio git
if ((Get-Command git -ErrorAction SilentlyContinue) -and (Test-Path (Join-Path $Hub '.git'))) {
    Push-Location $Hub
    git add -A | Out-Null
    git commit -m "skill $Nome $acao" | Out-Null
    Pop-Location
    Write-Host "Commit registrado no hub." -ForegroundColor Green
}
