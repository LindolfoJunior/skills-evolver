#Requires -Version 7
<#
.SYNOPSIS
Flags skills that assume one specific agent tool without saying so.

.DESCRIPTION
The hub is installed into Claude Code, Codex, Kimi, Qwen and Gemini through
junctions to the same folder, so every skill is loaded by every client. A skill
that silently assumes one of them -- a slash command, an MCP tool name, a
CLAUDE.md path -- misfires in the others, and the failure is quiet: the agent
follows an instruction that cannot work and reports success.

This does not forbid tool-specific content. It asks that it be DECLARED:

  * name the clients in the frontmatter (`agents:` or `compatible_tools:`), and
  * put a per-tool block around the tool-specific part, e.g.
    `### Claude Code` / `### Codex CLI`, or name the client in the line itself.

Read-only. Exits 1 if any skill in scope has an undeclared assumption, so it
can gate a promotion or an upstream merge.

This is a lint, not a verdict. It has a known false-positive class: a skill
whose SUBJECT is per-client configuration (lpbc_llm-wiki generates CLAUDE.md
and AGENTS.md templates; lpbc_skill-installer installs into each client) looks
coupled while being the portable case. Run with -Detail and read the lines
before changing anything -- the point is to surface candidates, not to decide.

.EXAMPLE
pwsh tools/skill-audit/check-tool-coupling.ps1
Audits every skill and prints the summary.

.EXAMPLE
pwsh tools/skill-audit/check-tool-coupling.ps1 -Skill lpbc_pm-skills -Detail
Audits one skill before editing or merging into it, listing each hit.
#>
param(
    [string]$HubRoot = (Split-Path (Split-Path $PSScriptRoot -Parent) -Parent),
    [string[]]$Skill,
    [switch]$Detail,
    [switch]$Quiet
)

$ErrorActionPreference = 'Stop'
$skillsRoot = Join-Path $HubRoot 'skills'

# A slash command, not a POSIX path and not an HTML closing tag. `/ar:setup`
# and `/wiki-log` are commands a client has to register; `/tmp/slides.json` is a
# path and `</div>` is markup, and neither says anything about portability.
#
# Four guards, each earned from a wrong reading of the hub's own text:
#   * the lookbehind rejects `<`, so `</div>` and `</script>` are markup;
#   * it also rejects `}`, so `{default_output_dir}/doc-{slug}.html` is a path;
#   * the trailing lookahead rejects `/`, so a path that continues is a path;
#   * the name list rejects a bare filesystem root such as `/tmp`, and the
#     kubernetes probe endpoints, which read exactly like a command and never
#     are one ("HTTP 200 from `/healthz`").
# The lookbehind deliberately allows a backtick and a table pipe: the first
# version required whitespace and so missed every `` `/cs:decide` `` in the hub.
$posixRoot = 'tmp|dev|usr|etc|var|opt|home|root|bin|sbin|lib|lib64|mnt|media|' +
             'proc|sys|srv|run|workspace|output|path|mingw64|ucrt64|c|d|' +
             'healthz|livez|readyz'

# What may NOT sit immediately before the slash. Every character here was
# scored against all 483 skills by try_rules.py before being added, because the
# last two narrowings each traded one wrong reading for another:
#   a quote    ('  ")      -- 15 false positives, 0 real commands lost
#   punctuation () > ] * ,) -- 14 false positives, 0 real commands lost
# `(` is deliberately absent: it precedes 3 real commands and 1 path.
# Rejecting a slash inside a fence, or in a table cell without backticks, was
# measured and refused: the first would have cost 73 real commands, the second
# 2 (`/cs:setup` and `/cs:unfreeze`, written bare in a table).
# What may not FOLLOW it, on the same measurement: `?` starts a query string
# (`/search?q=...`), `=` an attribute or a regex literal (`/href="..."`). Three
# and one false positive, no real command either way.
$lookbehind = '(?<![\w~./<}>\]*,''"-])'
$slashRx = $lookbehind + "/(?!(?:$posixRoot)(?![\w:-]))[a-z][a-z0-9-]+(?::[a-z0-9-]+)?(?![\w/.:?=-])"

# A marker and what it ties the skill to. Keep the list honest: a pattern that
# fires on ordinary prose is worse than no pattern at all.
$markers = @(
    @{ id = 'mcp-tool';     client = 'servidor MCP especifico'; rx = 'mcp__[a-z0-9_-]+' }
    @{ id = 'mcp-browser';  client = 'MCP de browser';          rx = '\b(browser_navigate|browser_batch|tabs_create|tabs_context|get_page_text|read_page)\b' }
    @{ id = 'mcp-vendor';   client = 'MCP de fornecedor';       rx = '\b(browserstack|testrail|atlassian)_[a-z_]+' }
    @{ id = 'claude-tool';  client = 'Claude Code';             rx = '\b(WebFetch|WebSearch|NotebookEdit|TodoWrite|Task tool|Bash tool)\b' }
    @{ id = 'claude-path';  client = 'Claude Code';             rx = '(CLAUDE\.md|\.claude/)' }
    @{ id = 'claude-cli';   client = 'Claude Code';             rx = '(claude mcp add|claude-code\b)' }
    @{ id = 'codex-path';   client = 'Codex / Kimi';            rx = '(AGENTS\.md|\.codex/)' }
    @{ id = 'codex-cli';    client = 'Codex';                   rx = 'npx agent-skills-cli' }
    @{ id = 'gemini-path';  client = 'Gemini';                  rx = '(\.gemini/|gemini-cli)' }
    @{ id = 'slash';        client = 'cliente com slash command'; rx = $slashRx }
)

# A per-tool block, or the client named on the line itself, counts as declared.
$blockRx = '(?mi)^#{2,4}\s*(Claude Code|Claude\.ai|Codex( CLI)?|Kimi|Qwen|Gemini( CLI)?|Cursor|OpenCode|Antigravity|OpenClaw)\b'
$inlineRx = '(?i)\b(Claude Code|Claude\.ai|Codex|Kimi|Qwen|Gemini|Cursor|OpenCode|Antigravity|OpenClaw)\b'

# So does the conditional convention of CONVENTION.md: the command stays, and a
# portable path stands beside it. The goal is to keep the shortcut's gain, not
# to strip it -- a skill that offers both is portable and must pass.
$conventionRx = '(?i)(onde registrado|where registered|se registrado|if registered|' +
                'Port[aá]vel \(qualquer cliente\)|Portable \(any client\))'

# How many lines above the hit still count as its context. The portable path is
# written before the shortcut, so the marker usually sits a line or two up.
$ctxLines = 3

# Some paths are not client-specific at all: a project folder the library
# itself creates and always uses is read the same way everywhere, and splitting
# it per client would break the skills that look for it. marketing-context
# calls `.claude/product-marketing-context.md` "the canonical path every
# marketing skill in this library reads", so naming it per client is a bug, not
# a fix. That is a fact about the file, not about one line, so a skill may
# declare it once with a portability note; it then covers that file's path
# marks. The note must name the clients, or it declares nothing.
# Accepts the colon inside or outside the bold: both are written in the wild,
# and an earlier version of this pattern matched only one of them.
# A blockquote is one structure, like a table and a fenced block: the note runs
# until the quote ends, and the client names usually sit on its second or third
# line. Reading only the first line made a correct four-line note declare
# nothing, while its own `~/.codex/` and `~/.qwen/` lines counted as new marks --
# the note made the score worse.
$pathNoteRx = '(?mi)^>\s*\*\*(Portability|Portabilidade):?\*\*:?.*(?:\r?\n>.*)*$'
$pathMarkers = @('claude-path', 'codex-path', 'gemini-path')

$dirs = Get-ChildItem -LiteralPath $skillsRoot -Directory |
        Where-Object { $_.Name -ne 'synced' -and (Test-Path (Join-Path $_.FullName 'SKILL.md')) }
if ($Skill) {
    $dirs = $dirs | Where-Object { $Skill -contains $_.Name }
    if (-not $dirs) { throw "Nenhuma skill encontrada para: $($Skill -join ', ')" }
}

$rows = [System.Collections.Generic.List[object]]::new()

foreach ($dir in $dirs) {
    $file = Join-Path $dir.FullName 'SKILL.md'
    if (-not (Test-Path -LiteralPath $file)) { continue }

    $text = [IO.File]::ReadAllText($file)
    $fm   = [regex]::Match($text, '(?s)\A---\r?\n(.*?)\r?\n---').Groups[1].Value
    $body = [regex]::Replace($text, '(?s)\A---\r?\n.*?\r?\n---\r?\n', '')

    $declared = @()
    if ($fm -match '(?ms)^agents:\s*\r?\n((?:\s+-\s+.+\r?\n?)+)') {
        $declared = [regex]::Matches($Matches[1], '(?m)-\s+(.+?)\s*$') |
                    ForEach-Object { $_.Groups[1].Value.Trim() }
    }
    elseif ($fm -match '(?m)^\s*compatible_tools:\s*\[([^\]]+)\]') {
        $declared = ($Matches[1] -split ',') | ForEach-Object { $_.Trim().Trim('"', "'") }
    }

    $hasBlock = $body -match $blockRx

    # A portability note declares this file's path marks, if it names clients.
    $noteM = [regex]::Match($body, $pathNoteRx)
    $hasPathNote = $noteM.Success -and ($noteM.Value -match $inlineRx)

    $found = [System.Collections.Generic.List[object]]::new()

    foreach ($m in $markers) {
        foreach ($hit in [regex]::Matches($body, $m.rx)) {
            # the line itself naming a client is a declaration.
            # The slash pattern can match starting ON the newline, so anchor the
            # line to the first non-newline character of the match.
            $at = $hit.Index
            while ($at -lt $body.Length -and ($body[$at] -eq "`n" -or $body[$at] -eq "`r")) { $at++ }
            $lineStart = $body.LastIndexOf("`n", [Math]::Min($at, $body.Length - 1)) + 1
            $lineEnd = $body.IndexOf("`n", $lineStart)
            if ($lineEnd -lt 0) { $lineEnd = $body.Length }
            $line = $body.Substring($lineStart, $lineEnd - $lineStart)

            # The convention marker may sit a few lines above the command.
            $ctxStart = $lineStart
            for ($b = 0; $b -lt $ctxLines -and $ctxStart -gt 0; $b++) {
                $ctxStart = $body.LastIndexOf("`n", [Math]::Max(0, $ctxStart - 2)) + 1
            }
            $context = $body.Substring($ctxStart, $lineEnd - $ctxStart)

            # A markdown table is one structure, and the hub documents its
            # commands in tables of a dozen rows. A fixed window of lines would
            # reach the top rows and miss the rest, so when the hit is in a
            # table, walk up its contiguous rows and take the header too.
            if ($line.TrimStart().StartsWith('|')) {
                $head = $lineStart
                while ($head -gt 0) {
                    $prev = $body.LastIndexOf("`n", [Math]::Max(0, $head - 2)) + 1
                    $prevEnd = $body.IndexOf("`n", $prev); if ($prevEnd -lt 0) { $prevEnd = $body.Length }
                    if (-not $body.Substring($prev, $prevEnd - $prev).TrimStart().StartsWith('|')) { break }
                    $head = $prev
                }
                if ($head -lt $ctxStart) {
                    $headEnd = $body.IndexOf("`n", $head); if ($headEnd -lt 0) { $headEnd = $body.Length }
                    $context = $body.Substring($head, $headEnd - $head) + "`n" + $context
                }
            }

            # A fenced block is one structure too, and the prose that introduces
            # it speaks for every line inside. Without this a note above a block
            # of five commands would cover the first three and leave the rest
            # reported, pushing the skill toward a marker on each line.
            $fenceOpen = -1
            $scan = 0
            while ($true) {
                $f = $body.IndexOf('```', $scan)
                if ($f -lt 0 -or $f -ge $lineStart) { break }
                $closeAt = $body.IndexOf('```', $f + 3)
                if ($closeAt -lt 0) { $fenceOpen = $f; break }
                if ($closeAt -gt $lineStart) { $fenceOpen = $f; break }
                $scan = $closeAt + 3
            }
            if ($fenceOpen -ge 0) {
                $head = $body.LastIndexOf("`n", [Math]::Max(0, $fenceOpen - 1)) + 1
                for ($b = 0; $b -lt $ctxLines -and $head -gt 0; $b++) {
                    $head = $body.LastIndexOf("`n", [Math]::Max(0, $head - 2)) + 1
                }
                if ($head -lt $ctxStart) {
                    $openEnd = $body.IndexOf("`n", $fenceOpen); if ($openEnd -lt 0) { $openEnd = $body.Length }
                    $context = $body.Substring($head, $openEnd - $head) + "`n" + $context
                }
            }

            $found.Add([pscustomobject]@{
                marcador = $m.id
                cliente  = $m.client
                trecho   = $hit.Value.Trim()
                linha    = $line.Trim()
                nomeado  = [bool](($line -match $inlineRx) -or
                                  ($context -match $conventionRx) -or
                                  ($hasPathNote -and $pathMarkers -contains $m.id))
            })
        }
    }

    if ($found.Count -eq 0) { continue }

    $undeclared = @($found | Where-Object { -not $_.nomeado })
    $status = if ($undeclared.Count -eq 0) { 'declarado' }
              elseif ($hasBlock)           { 'parcial' }
              elseif ($declared.Count -gt 1) { 'CONFLITO' }
              else                         { 'implicito' }

    $rows.Add([pscustomobject]@{
        skill        = $dir.Name
        status       = $status
        clientes_fm  = ($declared -join ',')
        bloco        = $hasBlock
        marcas       = $found.Count
        nao_nomeadas = $undeclared.Count
        tipos        = (($found.marcador | Select-Object -Unique) -join ',')
        detalhe      = $found
    })
}

$ordem = @{ 'CONFLITO' = 0; 'implicito' = 1; 'parcial' = 2; 'declarado' = 3 }
$rows = $rows | Sort-Object { $ordem[$_.status] }, { -$_.nao_nomeadas }, skill

if (-not $Quiet) {
    Write-Host "`nskills analisadas: $(@($dirs).Count) · com marca de ferramenta: $($rows.Count)`n"
    Write-Host 'status     significado'
    Write-Host 'CONFLITO   declara varios clientes, mas tem instrucao de um so, sem bloco'
    Write-Host 'implicito  nao declara cliente e nao isola a parte especifica'
    Write-Host 'parcial    tem bloco por ferramenta, mas nem toda marca esta dentro dele'
    Write-Host 'declarado  toda marca esta numa linha que nomeia o cliente'
    Write-Host ''
    $rows | Select-Object skill, status, nao_nomeadas, tipos, clientes_fm |
        Format-Table -AutoSize | Out-String -Width 200 | Write-Host

    foreach ($g in ($rows | Group-Object status | Sort-Object { $ordem[$_.Name] })) {
        Write-Host ('{0,-10} {1,4} skills' -f $g.Name, $g.Count)
    }
}

if ($Detail) {
    foreach ($r in $rows) {
        Write-Host "`n=== $($r.skill) [$($r.status)] ===" -ForegroundColor Cyan
        foreach ($d in ($r.detalhe | Where-Object { -not $_.nomeado })) {
            Write-Host ('  {0,-12} {1,-28} {2}' -f $d.marcador, $d.trecho,
                        ($d.linha.Substring(0, [Math]::Min(90, $d.linha.Length))))
        }
    }
}

$problemas = @($rows | Where-Object status -in 'CONFLITO', 'implicito')
if ($problemas.Count) {
    if (-not $Quiet) { Write-Host "`n$($problemas.Count) skill(s) com acoplamento nao declarado." -ForegroundColor Yellow }
    exit 1
}
exit 0
