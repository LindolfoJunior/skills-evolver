<#
.SYNOPSIS
Links every hub skill into selected AI clients without copying its content.
.DESCRIPTION
Existing real skill directories are compared with the hub. A newer or equally
dated divergent file blocks that skill. Older directories are backed up outside
the scanned skills folder before the link is created. No backup is overwritten.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [string]$SkillsRoot = (Split-Path $PSScriptRoot -Parent),
    [string]$HomeDirectory = $HOME,
    [ValidateSet('Claude','Codex','Kimi','Qwen')]
    [string[]]$Clients = @('Claude','Codex','Kimi','Qwen')
)
$ErrorActionPreference = 'Stop'
$SkillsRoot = (Resolve-Path -LiteralPath $SkillsRoot).Path
if ($env:OS -eq 'Windows_NT' -and $HomeDirectory -eq $HOME) {
    $current = [Environment]::GetEnvironmentVariable('AI_SKILLS_HOME', 'User')
    if ($current -ne $SkillsRoot -and $PSCmdlet.ShouldProcess('AI_SKILLS_HOME', "Set user environment variable to $SkillsRoot")) {
        [Environment]::SetEnvironmentVariable('AI_SKILLS_HOME', $SkillsRoot, 'User')
    }
} elseif ($HomeDirectory -eq $HOME) {
    $env:AI_SKILLS_HOME = $SkillsRoot
    Write-Host "Persist AI_SKILLS_HOME=$SkillsRoot in your shell profile for future sessions."
}
$dependencyManifest = Join-Path $SkillsRoot 'escritorio-juridico/referencias/dependencies.txt'
if (Test-Path -LiteralPath $dependencyManifest) {
    $referenceRoot = Split-Path $dependencyManifest -Parent
    foreach ($entry in (Get-Content -LiteralPath $dependencyManifest)) {
        $entry = $entry.Trim()
        if (-not $entry -or $entry.StartsWith('#')) { continue }
        if (-not (Test-Path -LiteralPath (Join-Path $referenceRoot $entry))) { throw "Promoted skill dependency missing: $entry" }
    }
}
$clientDirs = @{ Claude = '.claude'; Codex = '.codex'; Kimi = '.kimi-code'; Qwen = '.qwen' }
# Where each client reads its global rule file, and which hub file feeds it.
# Codex and Kimi share one source on purpose: no rule differs between them, so
# a file per client would only add copies that drift apart. Note Kimi reads
# ~/.agents/AGENTS.md, not ~/.kimi-code/AGENTS.md, even though its skills live
# under .kimi-code. Qwen gets skills but no rule file: add an entry here once
# it is installed and the name it reads is confirmed.
$globalRuleFiles = @{
    Claude = @{ Path = '.claude/CLAUDE.md'; Source = 'global/CLAUDE.md' }
    Codex  = @{ Path = '.codex/AGENTS.md'; Source = 'global/AGENTS.md' }
    Kimi   = @{ Path = '.agents/AGENTS.md'; Source = 'global/AGENTS.md' }
}
$linkType = if ($env:OS -eq 'Windows_NT') { 'Junction' } else { 'SymbolicLink' }
$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$results = [Collections.Generic.List[object]]::new()
function Compare-SkillDirectory([string]$hubPath, [string]$installedPath) {
    foreach ($file in (Get-ChildItem -LiteralPath $installedPath -Recurse -File)) {
        $relative = $file.FullName.Substring($installedPath.Length).TrimStart([IO.Path]::DirectorySeparatorChar, [IO.Path]::AltDirectorySeparatorChar)
        $sourceFile = Join-Path $hubPath $relative
        if (-not (Test-Path -LiteralPath $sourceFile)) { return "Local-only file: $relative" }
        $source = Get-Item -LiteralPath $sourceFile
        $different = $file.Length -ne $source.Length
        if (-not $different) { $different = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash -ne (Get-FileHash -LiteralPath $sourceFile -Algorithm SHA256).Hash }
        if ($different -and $file.LastWriteTimeUtc -ge $source.LastWriteTimeUtc) { return "Installed file is newer or equally dated: $relative" }
    }
    return $null
}
foreach ($client in $Clients) {
    $clientRoot = Join-Path $HomeDirectory $clientDirs[$client]
    $destination = Join-Path $clientRoot 'skills'
    $backupRoot = Join-Path $clientRoot "skill-backups/$stamp"
    if (Test-Path -LiteralPath $destination) {
        $rootItem = Get-Item -LiteralPath $destination -Force
        if ($rootItem.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            if ([string]$rootItem.Target -eq $SkillsRoot) {
                $results.Add([pscustomobject]@{ Client=$client; Skill='*'; Action='current-root-link'; Detail='' })
                if ($client -eq 'Kimi') { & (Join-Path $PSScriptRoot 'install-kimi-hook.ps1') -HomeDirectory $HomeDirectory -WhatIf:$WhatIfPreference }
                continue
            }
            throw "Client skills root is linked elsewhere: $destination"
        }
    }
    if (-not (Test-Path -LiteralPath $destination) -and $PSCmdlet.ShouldProcess($destination, 'Create skills directory')) {
        New-Item -ItemType Directory -Force -Path $destination | Out-Null
    }
    foreach ($skill in (Get-ChildItem -LiteralPath $SkillsRoot -Directory | Where-Object { Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md') })) {
        $link = Join-Path $destination $skill.Name
        $action = 'linked'
        if (Test-Path -LiteralPath $link) {
            $item = Get-Item -LiteralPath $link -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                $target = [string]$item.Target
                if ($target.TrimEnd('/','\') -eq $skill.FullName.TrimEnd('/','\')) {
                    $results.Add([pscustomobject]@{ Client=$client; Skill=$skill.Name; Action='current'; Detail='' })
                    continue
                }
                $action = 'relinked'
            } else {
                $conflict = Compare-SkillDirectory $skill.FullName $link
                if ($conflict) {
                    $results.Add([pscustomobject]@{ Client=$client; Skill=$skill.Name; Action='conflict'; Detail=$conflict })
                    continue
                }
                $action = 'backed-up-and-linked'
            }
            if ($PSCmdlet.ShouldProcess($link, $action)) {
                if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) { $item.Delete() }
                else {
                    New-Item -ItemType Directory -Force -Path $backupRoot | Out-Null
                    $backup = Join-Path $backupRoot $skill.Name
                    if (Test-Path -LiteralPath $backup) { throw "Backup exists: $backup" }
                    Move-Item -LiteralPath $link -Destination $backup
                }
            }
        }
        if ($PSCmdlet.ShouldProcess($link, "Create $linkType to $($skill.FullName)")) {
            New-Item -ItemType $linkType -Path $link -Target $skill.FullName | Out-Null
        }
        $results.Add([pscustomobject]@{ Client=$client; Skill=$skill.Name; Action=$action; Detail='' })
    }
    if ($client -eq 'Kimi') { & (Join-Path $PSScriptRoot 'install-kimi-hook.ps1') -HomeDirectory $HomeDirectory -WhatIf:$WhatIfPreference }
}
# Global rule files: one source in the hub, linked into every client, so the
# rules are maintained in a single versioned place.
$hubRoot = Split-Path $SkillsRoot -Parent
$ruleResults = [Collections.Generic.List[object]]::new()
foreach ($client in $Clients) {
    if (-not $globalRuleFiles.ContainsKey($client)) { continue }
    $map = $globalRuleFiles[$client]
    $source = Join-Path $hubRoot $map.Source
    $destination = Join-Path $HomeDirectory $map.Path
    if (-not (Test-Path -LiteralPath $source)) {
        $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='missing-source'; Detail=$source })
        continue
    }
    $source = (Resolve-Path -LiteralPath $source).Path
    if (Test-Path -LiteralPath $destination) {
        $item = Get-Item -LiteralPath $destination -Force
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            if ([string]$item.Target -eq $source) {
                $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='current'; Detail='' })
                continue
            }
            if ($PSCmdlet.ShouldProcess($destination, 'Remove link pointing elsewhere')) { $item.Delete() }
        } elseif ((Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash) {
            if ($PSCmdlet.ShouldProcess($destination, 'Replace identical copy with a link')) { Remove-Item -LiteralPath $destination -Force }
        } else {
            # Never discard rules the user may have edited by hand.
            $backup = Join-Path (Split-Path $destination -Parent) ("{0}.backup-{1}" -f (Split-Path $destination -Leaf), $stamp)
            if ($PSCmdlet.ShouldProcess($destination, "Back up to $backup")) {
                Move-Item -LiteralPath $destination -Destination $backup
                $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='backed-up'; Detail=$backup })
            } else {
                # -WhatIf moved nothing: say so, instead of reporting a backup
                # that does not exist.
                $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='would-back-up'; Detail=$backup })
            }
        }
    }
    $parent = Split-Path $destination -Parent
    if (-not (Test-Path -LiteralPath $parent) -and $PSCmdlet.ShouldProcess($parent, 'Create client directory')) {
        New-Item -ItemType Directory -Force -Path $parent | Out-Null
    }
    if ($PSCmdlet.ShouldProcess($destination, "Link to $source")) {
        try {
            New-Item -ItemType SymbolicLink -Path $destination -Target $source -ErrorAction Stop | Out-Null
            $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='linked'; Detail='' })
        } catch {
            # Windows needs Developer Mode or elevation for file symlinks. A copy
            # still works, but it has to be refreshed by re-running this script.
            Copy-Item -LiteralPath $source -Destination $destination -Force
            $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='copied'; Detail='symlink denied; re-run after hub changes' })
        }
    } else {
        $ruleResults.Add([pscustomobject]@{ Client=$client; File=$map.Path; Action='would-link'; Detail=$source })
    }
}
# The per-client rule files are one text under two names: the only intended
# difference is which file name each one calls itself by. A silent divergence
# between them is exactly what moving the rules into the hub set out to stop,
# so compare the sources and say so instead of linking two different rulebooks.
$ruleSources = @($globalRuleFiles.Values | ForEach-Object { $_.Source } | Sort-Object -Unique)
if ($ruleSources.Count -gt 1) {
    $bodies = foreach ($relative in $ruleSources) {
        $path = Join-Path $hubRoot $relative
        if (-not (Test-Path -LiteralPath $path)) { continue }
        [pscustomobject]@{
            Source = $relative
            Body   = ([IO.File]::ReadAllText($path) -replace 'CLAUDE\.md|AGENTS\.md', '<RULES>')
        }
    }
    if (@($bodies.Body | Sort-Object -Unique).Count -gt 1) {
        Write-Warning ("Global rule files diverge beyond their own file name ({0}). They are meant to be one text: reconcile them in the hub before relying on either." -f ($bodies.Source -join ' vs '))
    }
}
$results | Group-Object Client,Action | Select-Object Count,Name | Format-Table -AutoSize
if ($ruleResults.Count) {
    Write-Host 'Global rule files:'
    $ruleResults | Format-Table -AutoSize
    $copied = @($ruleResults | Where-Object Action -eq 'copied')
    if ($copied) { Write-Warning "$($copied.Count) rule file(s) copied instead of linked. Enable Developer Mode (or run elevated) and re-run to link them." }
    $missing = @($ruleResults | Where-Object Action -eq 'missing-source')
    if ($missing) { Write-Warning "$($missing.Count) rule file(s) have no source in the hub." }
}
$conflicts = @($results | Where-Object Action -eq 'conflict')
if ($conflicts) { $conflicts | Format-Table -AutoSize; throw "$($conflicts.Count) skill conflicts need reconciliation before linking." }
