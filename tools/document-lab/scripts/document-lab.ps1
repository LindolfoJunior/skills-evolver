param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$DocumentLabArgs
)

$ErrorActionPreference = 'Stop'
$toolRoot = Split-Path -Parent $PSScriptRoot
$testContainer = Join-Path $PSScriptRoot 'test-container.ps1'
$allowLocalFallback = $env:DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK -in @('1', 'true', 'TRUE', 'yes', 'YES')
$configuredPythonExists = $env:DOCUMENT_LAB_PYTHON -and (
    (Test-Path -LiteralPath $env:DOCUMENT_LAB_PYTHON) -or
    (Get-Command $env:DOCUMENT_LAB_PYTHON -ErrorAction SilentlyContinue)
)
$python = if ($configuredPythonExists) {
    $env:DOCUMENT_LAB_PYTHON
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    'py'
} else {
    'python'
}

Push-Location $toolRoot
try {
    if (-not $env:DOCUMENT_LAB_SKIP_CONTAINER_BOOTSTRAP) {
        try {
            & $testContainer
        }
        catch {
            $bootstrapFailure = "Test container bootstrap failed: $($_.Exception.Message)"
            if (-not $allowLocalFallback) {
                throw "$bootstrapFailure Local fallback is blocked by default. After documenting why Docker cannot be used, set DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK=1 to authorize it explicitly."
            }
            Write-Warning $bootstrapFailure
            Write-Warning 'Explicit local fallback authorization detected through DOCUMENT_LAB_ALLOW_LOCAL_FALLBACK=1.'
        }
    }
    & $python '.\document_lab_cli.py' @DocumentLabArgs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
