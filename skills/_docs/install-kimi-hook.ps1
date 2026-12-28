[CmdletBinding(SupportsShouldProcess = $true)]
param([string]$HomeDirectory = $HOME)
$ErrorActionPreference = 'Stop'
$hook = Join-Path $PSScriptRoot 'hooks/kimi-skill-hub-prompt.ps1'
if (-not (Test-Path -LiteralPath $hook)) { throw "Kimi hook missing: $hook" }
$config = Join-Path (Join-Path $HomeDirectory '.kimi-code') 'config.toml'
$shell = if ($env:OS -eq 'Windows_NT') { 'powershell' } else { 'pwsh' }
$command = "$shell -NoProfile -File `"$hook`""
$encodedCommand = ConvertTo-Json -Compress $command
$block = "`n# Shared skills hub: read and evolve LEARNINGS.md in the same task.`n[[hooks]]`nevent = `"UserPromptSubmit`"`nmatcher = `".{10,}`"`ncommand = $encodedCommand`ntimeout = 10`n"
$existing = if (Test-Path -LiteralPath $config) { [IO.File]::ReadAllText($config) } else { '' }
$cleaned = [regex]::Replace($existing, '(?ms)^\[\[hooks\]\][ \t]*\r?\n(?:(?!^[ \t]*\[).)*?(?=^[ \t]*\[|\z)', {
    param($match)
    if ($match.Value -match 'skill-hub-(prompt|stop)\.ps1') { '' } else { $match.Value }
})
$cleaned = [regex]::Replace($cleaned, '(?m)^# Shared skills hub: read and evolve LEARNINGS\.md in the same task\.\r?\n', '')
$updated = $cleaned.TrimEnd() + "`n" + $block
if ($existing -ne $updated -and $PSCmdlet.ShouldProcess($config, 'Update managed Kimi hook')) {
    New-Item -ItemType Directory -Force (Split-Path $config -Parent) | Out-Null
    if (Test-Path -LiteralPath $config) { Copy-Item -LiteralPath $config -Destination "$config.$(Get-Date -Format yyyyMMdd-HHmmss).bak" }
    [IO.File]::WriteAllText($config, $updated, [Text.UTF8Encoding]::new($false))
}
