#Requires -Version 7
<#
.SYNOPSIS
Guards the slash-command pattern used by check-tool-coupling.ps1.

.DESCRIPTION
The first version of that pattern read POSIX paths as slash commands, so
`/tmp/slides.json` and `/dev/stdin` were reported as portability problems and
two skills were flagged for nothing. These cases come from the real hub text
that exposed it, plus the traps around it. Run this after any edit to the
pattern.

Exits 1 on the first mismatch.
#>
param([switch]$Quiet)

$ErrorActionPreference = 'Stop'

# Keep in step with $slashRx in check-tool-coupling.ps1.
$checker = Join-Path $PSScriptRoot 'check-tool-coupling.ps1'
$src = [IO.File]::ReadAllText($checker)
$rootsM = [regex]::Match($src, "(?s)\`$posixRoot = '(.*?)'\s*\+\s*`r?`n\s*'(.*?)'")
if (-not $rootsM.Success) { throw "Nao achei \$posixRoot em $checker" }
$posixRoot = $rootsM.Groups[1].Value + $rootsM.Groups[2].Value
$rxM = [regex]::Match($src, '(?m)^\$slashRx = "(.*)"$')
if (-not $rxM.Success) { throw "Nao achei \$slashRx em $checker" }
$slashRx = $rxM.Groups[1].Value -replace '\$posixRoot', $posixRoot

$cases = @(
    # commands a client has to register -- these must be caught
    @{ text = '/ar:setup --domain custom --name tam-triangulation'; expect = $true }
    @{ text = '/ar:loop custom/tam-triangulation';                  expect = $true }
    @{ text = '/wiki-ingest ~/vaults/research/raw/paper.pdf';       expect = $true }
    @{ text = '/wiki-lint';                                         expect = $true }
    @{ text = 'Run `/pw:pw-init` to scaffold';                      expect = $true }
    @{ text = '| `/helm:create` | Chart Scaffolding |';             expect = $true }
    @{ text = 'use /code-review ultra for a deep pass';             expect = $true }
    @{ text = '/cs:brief then /cs:decide';                          expect = $true }

    # paths and prose -- these must not be caught
    @{ text = '--input <path>.md --output /tmp/slides.json';        expect = $false }
    @{ text = '--slides /tmp/slides.json --output /tmp/deck.json';  expect = $false }
    @{ text = '--file /dev/stdin --output document.html';           expect = $false }
    @{ text = 'grave em /tmp';                                      expect = $false }
    @{ text = 'o binario fica em /usr/local/bin';                   expect = $false }
    @{ text = 'veja ~/.config/markdown-html/design-system.json';    expect = $false }
    @{ text = 'decida entre isso e/ou aquilo';                      expect = $false }
    @{ text = 'monte em /workspace/generated';                      expect = $false }
    @{ text = 'salve em /output/lanes.json';                        expect = $false }
    @{ text = 'o caminho /home/user/file.txt';                      expect = $false }
    @{ text = 'rode em C:/Users/lindo/skills';                      expect = $false }
    @{ text = 'monte o volume em /mnt/data';                        expect = $false }
    @{ text = 'leia /proc/mounts';                                  expect = $false }

    # HTML closing tags -- markup, not commands
    @{ text = '<div class="card">texto</div>';                      expect = $false }
    @{ text = '</script>';                                          expect = $false }
    @{ text = '  </section>';                                       expect = $false }
    @{ text = '<ul><li>um</li></ul>';                               expect = $false }
)

$failures = 0
foreach ($c in $cases) {
    $match = [regex]::Match($c.text, $slashRx)
    $hit = [bool]$match.Success
    $ok = ($hit -eq $c.expect)
    if (-not $ok) { $failures++ }
    if (-not $Quiet -or -not $ok) {
        '{0}  esperado={1,-5} obteve={2,-5} {3,-16} {4}' -f
            $(if ($ok) { 'ok   ' } else { 'FALHA' }), $c.expect, $hit, $match.Value, $c.text
    }
}

Write-Host "`ncasos: $($cases.Count)  falhas: $failures"
exit $(if ($failures) { 1 } else { 0 })
