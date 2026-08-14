# Creates local Windows junctions from Claude Code/Codex skill folders to this
# repository's shared skills directory. It does not copy or modify skills.

$ErrorActionPreference = 'Stop'

function Write-Step($Message) {
    Write-Host "`n==> $Message" -ForegroundColor Cyan
}

function Write-Ok($Message) {
    Write-Host "    [OK] $Message" -ForegroundColor Green
}

function Write-Warn($Message) {
    Write-Host "    [WARN] $Message" -ForegroundColor Yellow
}

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = Split-Path -Parent $ScriptDir
$SkillsRoot = Join-Path $RepoRoot 'skills'
$Stamp = Get-Date -Format 'yyyyMMdd-HHmmss'

if (-not (Test-Path -LiteralPath $SkillsRoot)) {
    throw "Shared skills directory not found: $SkillsRoot"
}

Write-Step "Using shared skills directory"
Write-Host "    $SkillsRoot"

$Links = @(
    @{ Name = 'Claude Code'; Dir = (Join-Path $env:USERPROFILE '.claude'); Link = (Join-Path $env:USERPROFILE '.claude\skills') },
    @{ Name = 'Codex'; Dir = (Join-Path $env:USERPROFILE '.codex'); Link = (Join-Path $env:USERPROFILE '.codex\skills') },
    @{ Name = 'Kimi Code'; Dir = (Join-Path $env:USERPROFILE '.kimi-code'); Link = (Join-Path $env:USERPROFILE '.kimi-code\skills') },
    @{ Name = 'Qwen'; Dir = (Join-Path $env:USERPROFILE '.qwen'); Link = (Join-Path $env:USERPROFILE '.qwen\skills') }
)

foreach ($Item in $Links) {
    Write-Step "Configuring $($Item.Name)"

    if (-not (Test-Path -LiteralPath $Item.Dir)) {
        New-Item -ItemType Directory -Path $Item.Dir | Out-Null
        Write-Ok "Created directory: $($Item.Dir)"
    }

    if (Test-Path -LiteralPath $Item.Link) {
        $Existing = Get-Item -LiteralPath $Item.Link
        if ($Existing.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            $Target = $Existing.Target
            if ($Target -eq $SkillsRoot) {
                Write-Ok "Already points to shared skills"
                continue
            }
        }

        $Backup = "$($Item.Link).bak-$Stamp"
        Move-Item -LiteralPath $Item.Link -Destination $Backup
        Write-Warn "Moved existing skills folder to: $Backup"
    }

    New-Item -ItemType Junction -Path $Item.Link -Target $SkillsRoot | Out-Null
    Write-Ok "$($Item.Link) -> $SkillsRoot"
}

Write-Step "Done"
Write-Host "Restart Claude Code/Codex/Kimi Code/Qwen before checking the shared skills."
