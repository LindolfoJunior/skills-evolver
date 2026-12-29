#Requires -Version 7
<#
.SYNOPSIS
Regenerates the deterministic goal router of every area orchestrator.

.DESCRIPTION
Derive -> render -> verify, all three Python stages inside the Document Lab
container, as the hub's CLAUDE.md requires. Nothing reaches skills/ unless all
twelve routers pass their smoke test, so a bad description cannot silently
break routing.

Run it after editing the frontmatter `description` of any skill an area router
routes to, or after adding a lane to derive_lanes.py's ROUTERS table.

.EXAMPLE
pwsh tools/area-routers/regen-area-routers.ps1
Regenerates and reports; writes nothing.

.EXAMPLE
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
Regenerates, verifies, and only then writes the routers into skills/.
#>
param(
    [switch]$Apply,
    [int]$MaxPerLane = 14,
    [double]$CommonCeiling = 0.15
)

$ErrorActionPreference = 'Stop'

$hubRoot = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$skillsRoot = Join-Path $hubRoot 'skills'
$documentLab = Join-Path $hubRoot 'tools/document-lab/scripts/document-lab.ps1'
if (-not (Test-Path -LiteralPath $documentLab)) {
    throw "Document Lab nao encontrado em $documentLab"
}

$work = Join-Path ([IO.Path]::GetTempPath()) ("area-routers-" + [guid]::NewGuid().ToString('N').Substring(0, 8))
$out = Join-Path $work 'out'
New-Item -ItemType Directory -Path $out -Force | Out-Null

try {
    # The container mounts only the workspace, and read-only. Export the
    # frontmatter the derivation needs instead of mounting the whole hub.
    Write-Host 'Exportando frontmatter das skills...' -ForegroundColor Cyan
    $meta = [ordered]@{}
    Get-ChildItem -LiteralPath $skillsRoot -Directory |
        Where-Object Name -ne 'synced' |
        ForEach-Object {
            $file = Join-Path $_.FullName 'SKILL.md'
            if (-not (Test-Path -LiteralPath $file)) { return }
            $text = [IO.File]::ReadAllText($file)
            $fm = if ($text -match '(?s)\A---\r?\n(.*?)\r?\n---') { $Matches[1] } else { '' }
            $meta[$_.Name] = @{ frontmatter = $fm }
        }
    Write-Host "  $($meta.Count) skills"
    $meta | ConvertTo-Json -Depth 4 -Compress |
        Set-Content -LiteralPath (Join-Path $work 'hub-frontmatter.json') -Encoding utf8

    foreach ($stage in 'derive_lanes.py', 'emit_routers.py', 'check_routers.py') {
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $stage) -Destination $work -Force
    }

    function Invoke-Stage {
        param([string]$Script, [string[]]$Arguments)
        $before = Get-Date
        $call = @('python', '--workspace', $work, '--output', $out,
                  (Join-Path $work $Script), '--') + $Arguments
        & $documentLab @call *>&1 | Out-Null
        $report = Get-ChildItem -LiteralPath $out -Recurse -Filter 'python-worker-*.json' |
                  Where-Object LastWriteTime -ge $before |
                  Sort-Object LastWriteTime | Select-Object -Last 1
        if (-not $report) { throw "O container nao produziu relatorio para $Script." }
        return Get-Content -LiteralPath $report.FullName -Raw | ConvertFrom-Json
    }

    Write-Host 'Derivando as lanes...' -ForegroundColor Cyan
    $r = Invoke-Stage 'derive_lanes.py' @(
        '--frontmatter', '/workspace/hub-frontmatter.json',
        '--out', '/output/lanes.json',
        '--max-per-lane', "$MaxPerLane",
        '--common-ceiling', "$CommonCeiling")
    if ($r.return_code -ne 0) { Write-Host $r.stderr; throw 'derive_lanes.py falhou.' }
    Write-Host $r.stderr
    Copy-Item -LiteralPath (Join-Path $out 'lanes.json') -Destination $work -Force

    Write-Host 'Renderizando os routers...' -ForegroundColor Cyan
    $r = Invoke-Stage 'emit_routers.py' @(
        '--lanes', '/workspace/lanes.json', '--out-dir', '/output/generated')
    if ($r.return_code -ne 0) { Write-Host $r.stderr; throw 'emit_routers.py falhou.' }
    Copy-Item -LiteralPath (Join-Path $out 'generated') -Destination $work -Recurse -Force

    Write-Host 'Verificando...' -ForegroundColor Cyan
    $r = Invoke-Stage 'check_routers.py' @('--root', '/workspace/generated')
    Write-Host $r.stdout
    if ($r.stderr) { Write-Host $r.stderr -ForegroundColor Yellow }
    if ($r.return_code -ne 0) {
        throw 'Smoke test falhou; nada foi gravado em skills/.'
    }

    if (-not $Apply) {
        Write-Host "`nTudo passou. Rode de novo com -Apply para gravar em skills/." -ForegroundColor Green
        return
    }

    Write-Host "`nGravando em skills/..." -ForegroundColor Cyan
    Get-ChildItem -LiteralPath (Join-Path $work 'generated') -Recurse -Filter '*.py' |
        ForEach-Object {
            $rel = $_.FullName.Substring((Join-Path $work 'generated').Length + 1)
            $dest = Join-Path $skillsRoot $rel
            New-Item -ItemType Directory -Path ([IO.Path]::GetDirectoryName($dest)) -Force | Out-Null
            Copy-Item -LiteralPath $_.FullName -Destination $dest -Force
            Write-Host "  $rel"
        }
    Write-Host 'Pronto.' -ForegroundColor Green
}
finally {
    Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue
}
