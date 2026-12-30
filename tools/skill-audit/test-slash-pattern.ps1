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
# The list is a concatenation that grows a part at a time, so read every
# quoted literal of the assignment and join them. An earlier version of this
# test hard-coded two parts and silently dropped the third.
# Match the assignment itself, not everything up to the next variable: comments
# now sit between them, and their apostrophes used to be read as list parts.
$assign = [regex]::Match($src, "(?s)\`$posixRoot = ((?:'[^']*'\s*\+\s*\r?\n\s*)*'[^']*')")
if (-not $assign.Success) { throw "Nao achei a atribuicao de \$posixRoot em $checker" }
$parts = [regex]::Matches($assign.Groups[1].Value, "'([^']*)'") | ForEach-Object { $_.Groups[1].Value }
if (-not $parts) { throw "Nao achei literais em \$posixRoot" }
$posixRoot = -join $parts
# The lookbehind is its own single-quoted variable, so a double quote can sit
# in its character class without escaping games.
$lbM = [regex]::Match($src, "(?m)^\`$lookbehind = '(.*)'$")
if (-not $lbM.Success) { throw "Nao achei \$lookbehind em $checker" }
$lookbehind = $lbM.Groups[1].Value -replace "''", "'"

$rxM = [regex]::Match($src, '(?m)^\$slashRx = \$lookbehind \+ "(.*)"$')
if (-not $rxM.Success) { throw "Nao achei \$slashRx em $checker" }
$slashRx = $lookbehind + ($rxM.Groups[1].Value -replace '\$posixRoot', $posixRoot)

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

    # quoted strings and punctuation: a route or a path, measured as such
    @{ text = 'router = APIRouter(prefix="/users", tags=["users"])';   expect = $false }
    @{ text = "revalidatePath('/products')";                           expect = $false }
    @{ text = 'redirect("/billing?reason=subscription_required")';     expect = $false }
    @{ text = 'ENTRYPOINT ["/server"]';                                expect = $false }
    @{ text = 'leia /proc/*/cmdline';                                  expect = $false }
    @{ text = '[RATE]/hr para horas excedentes';                       expect = $false }
    @{ text = 'pays [AMOUNT]/month platform fee';                      expect = $false }

    # but a command in parentheses is still a command: `(` stays allowed
    @{ text = '- **Playground plugin** (`/playground`) builds controls'; expect = $true }

    # kubernetes probe endpoints -- never a command
    @{ text = 'a concrete observable ("HTTP 200 from `/healthz`")';   expect = $false }
    @{ text = 'probe `/readyz` and `/livez`';                         expect = $false }

    # a path built from a template variable continues after the brace
    @{ text = '`{default_output_dir}/doc-{slug}.html`';              expect = $false }
    @{ text = 'writes {out}/deck-{slug}.html';                       expect = $false }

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
