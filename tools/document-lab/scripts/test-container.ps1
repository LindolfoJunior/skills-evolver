[CmdletBinding(PositionalBinding = $false)]
param(
    [string[]]$PythonRequirements = @(),
    [string[]]$NpmPackages = @(),
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Command
)

$ErrorActionPreference = 'Stop'
$toolRoot = Split-Path -Parent $PSScriptRoot
$workspaceRoot = (Resolve-Path (Join-Path $toolRoot '..\..')).Path
$outputRoot = Join-Path $workspaceRoot 'work\.document-lab'
$composeFile = Join-Path $toolRoot 'compose.yaml'

if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw 'Docker command not found. Start or install Docker before using local fallback.'
}

docker info *> $null
if ($LASTEXITCODE -ne 0) {
    throw 'Docker daemon is unavailable. Start Docker before using local fallback.'
}

New-Item -ItemType Directory -Force -Path $outputRoot | Out-Null
$env:DOCUMENT_LAB_WORKSPACE = $workspaceRoot
$env:DOCUMENT_LAB_OUTPUT = $outputRoot

$containerId = docker compose -f $composeFile ps -q test-runner
$running = $false
if ($containerId) {
    $running = (docker inspect --format '{{.State.Running}}' $containerId) -eq 'true'
}

if (-not $running) {
    Write-Host 'Test container is not running; building and starting it first.'
    docker compose -f $composeFile up -d --build --wait test-runner
    if ($LASTEXITCODE -ne 0) {
        throw 'Unable to start the test container.'
    }
}

foreach ($requirementsFile in $PythonRequirements) {
    $resolved = (Resolve-Path $requirementsFile).Path
    $relative = [IO.Path]::GetRelativePath($workspaceRoot, $resolved).Replace('\', '/')
    if ($relative.StartsWith('../')) {
        throw "Requirements file must be inside the workspace: $resolved"
    }
    docker compose -f $composeFile exec -T test-runner python -m pip install --user -r "/workspace/$relative"
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

if ($NpmPackages.Count -gt 0) {
    docker compose -f $composeFile exec -T test-runner npm install --global @NpmPackages
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
}

if ($Command.Count -eq 0) {
    docker compose -f $composeFile ps test-runner
    exit $LASTEXITCODE
}

docker compose -f $composeFile exec -T test-runner @Command
exit $LASTEXITCODE
