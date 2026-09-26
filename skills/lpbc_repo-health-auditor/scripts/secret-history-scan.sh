#!/usr/bin/env bash
# Scan the full commit history of a repository (every branch by default,
# every added line in every diff) for text that looks like a leaked secret.
#
# This is deliberately different from reviewing a single diff: a credential
# that was committed and then "removed" in a later commit is NOT gone. Git
# history is a chain of immutable snapshots — a follow-up commit that
# deletes a line only adds a new snapshot on top; the old snapshot, and the
# secret inside it, is still fully reachable through the commit graph
# (`git show <old-commit>:<path>`, or simply checking out that commit)
# unless the history itself is rewritten and force-pushed. Scanning only
# the current tree or the latest diff would miss exactly this case.
#
# This script is read-only. It never rewrites history and never suggests
# filter-branch / filter-repo / force-push as a fix. If it finds something
# real, the immediate action is to rotate the credential at the provider —
# rewriting history to scrub it is a separate, much more disruptive step
# that breaks every other clone of the repository and should only happen
# later, deliberately, with the team's coordination.
set -euo pipefail

repo="."
branch=""
since=""
format="table"
min_confidence="low"

print_usage() {
    cat <<'USAGE'
Usage: secret-history-scan.sh [OPTIONS]

Scan a repository's full commit history (all branches by default) for
credential-shaped strings, including ones only present in old or deleted
commits. Read-only: never modifies the repository.

Options:
  --repo PATH         Path to the git repository (default: current directory)
  --branch BRANCH     Scan only this ref instead of --all
  --since DATE        Only consider commits on or after DATE (e.g. 2024-01-01)
  --format FORMAT     table | csv | json (default: table)
  --min-confidence L  Lowest confidence tier to report: low | medium | high
                       (default: low)
  -h, --help          Show this help text
USAGE
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --repo) repo="$2"; shift 2 ;;
        --branch) branch="$2"; shift 2 ;;
        --since) since="$2"; shift 2 ;;
        --format) format="$2"; shift 2 ;;
        --min-confidence) min_confidence="$2"; shift 2 ;;
        -h|--help) print_usage; exit 0 ;;
        *) echo "Error: unknown option '$1'" >&2; exit 1 ;;
    esac
done

if ! git -C "$repo" rev-parse --git-dir >/dev/null 2>&1; then
    echo "Error: '$repo' is not a git repository" >&2
    exit 1
fi

case "$min_confidence" in
    low|medium|high) ;;
    *) echo "Error: --min-confidence must be low, medium, or high" >&2; exit 1 ;;
esac

case "$format" in
    table|csv|json) ;;
    *) echo "Error: --format must be table, csv, or json" >&2; exit 1 ;;
esac

# Confidence tiers mirror the credential-format checklist this hub's
# code-reviewer skill already applies to single diffs (see
# skills/code-reviewer/rules/universal.md), so a secret gets flagged the
# same way whether it is caught in a PR review or in a full-history scan.
# Each entry is "EREGEX<TAB>Label"; order matters — the first tier/pattern
# that matches wins, so specific formats are listed before generic ones.
HIGH_CONFIDENCE=$'AKIA[0-9A-Z]{16}\tAWS Access Key
-----BEGIN (RSA |DSA |EC |OPENSSH )?PRIVATE KEY-----\tPrivate Key
gh[pousr]_[A-Za-z0-9_]{36,}\tGitHub Token
glpat-[A-Za-z0-9_-]{20,}\tGitLab Token
xox[abprs]-[A-Za-z0-9-]{10,}\tSlack Token
hooks\\.slack\\.com/services/T[A-Z0-9]{8,}/B[A-Z0-9]{8,}/[A-Za-z0-9]{20,}\tSlack Webhook
sk_(live|test)_[A-Za-z0-9]{24,}\tStripe Secret Key
rk_(live|test)_[A-Za-z0-9]{24,}\tStripe Restricted Key
sk-[A-Za-z0-9]{32,}\tOpenAI-style API Key
AC[a-f0-9]{32}\tTwilio Account SID
eyJ[A-Za-z0-9_-]{10,}\\.eyJ[A-Za-z0-9_-]{10,}\\.[A-Za-z0-9_-]{10,}\tJWT'

MEDIUM_CONFIDENCE=$'aws_secret_access_key["\']?[[:space:]]*[:=][[:space:]]*["\']?[A-Za-z0-9/+=]{30,}\tAWS Secret Key
AZURE[_-](CLIENT|TENANT|SUBSCRIPTION)[_-](SECRET|KEY|ID)[[:space:]]*[:=][[:space:]]*["\'][^"\']{8,}\tAzure Credential
SG\\.[A-Za-z0-9_-]{20,}\\.[A-Za-z0-9_-]{40,}\tSendGrid Key'

LOW_CONFIDENCE=$'[Aa][Pp][Ii][_-]?[Kk][Ee][Yy][[:space:]]*[:=][[:space:]]*["\'][A-Za-z0-9_-]{16,}["\']\tGeneric API Key
[Aa][Pp][Ii][_-]?[Ss][Ee][Cc][Rr][Ee][Tt][[:space:]]*[:=][[:space:]]*["\'][A-Za-z0-9_-]{16,}["\']\tGeneric API Secret
[Ss][Ee][Cc][Rr][Ee][Tt][_-]?[Kk][Ee][Yy][[:space:]]*[:=][[:space:]]*["\'][A-Za-z0-9_-]{16,}["\']\tGeneric Secret Key
[Aa][Cc][Cc][Ee][Ss][Ss][_-]?[Tt][Oo][Kk][Ee][Nn][[:space:]]*[:=][[:space:]]*["\'][A-Za-z0-9_-]{16,}["\']\tGeneric Access Token
[Pp][Aa][Ss][Ss][Ww][Oo][Rr][Dd][[:space:]]*[:=][[:space:]]*["\'][^"\']{8,}["\']\tHardcoded Password'

case "$min_confidence" in
    high)   active_patterns="HIGH:${HIGH_CONFIDENCE}" ;;
    medium) active_patterns=$'HIGH:'"${HIGH_CONFIDENCE}"$'\nMEDIUM:'"${MEDIUM_CONFIDENCE}" ;;
    low)    active_patterns=$'HIGH:'"${HIGH_CONFIDENCE}"$'\nMEDIUM:'"${MEDIUM_CONFIDENCE}"$'\nLOW:'"${LOW_CONFIDENCE}" ;;
esac

log_args=(log --diff-filter=ACMR -p)
if [[ -n "$branch" ]]; then
    log_args+=("$branch")
else
    log_args+=(--all)
fi
[[ -n "$since" ]] && log_args+=(--since="$since")

findings_file=$(mktemp)
trap 'rm -f "$findings_file"' EXIT

# A single awk process walks the whole patch stream and does the pattern
# matching itself (gawk's own regex engine), instead of a bash loop that
# forks grep/sed per added line per candidate pattern. On Windows, where
# process spawning is much more expensive than on Unix, that per-line
# subprocess fan-out is the difference between seconds and many minutes
# on a repository with real history.
git -C "$repo" "${log_args[@]}" 2>/dev/null | ACTIVE_PATTERNS="$active_patterns" awk -v OFS='\t' '
    BEGIN {
        n = split(ENVIRON["ACTIVE_PATTERNS"], rawlines, "\n")
        tier_count = 0
        for (i = 1; i <= n; i++) {
            line = rawlines[i]
            if (line ~ /^(HIGH|MEDIUM|LOW):/) {
                colon = index(line, ":")
                tier_count++
                tier[tier_count] = substr(line, 1, colon - 1)
                rest = substr(line, colon + 1)
            } else {
                rest = line
            }
            tab = index(rest, "\t")
            if (tab == 0) continue
            pat_count++
            pattern[pat_count] = substr(rest, 1, tab - 1)
            label[pat_count] = substr(rest, tab + 1)
            pat_tier[pat_count] = tier[tier_count]
        }
    }
    /^commit / {
        current_commit = substr($0, 8, 8)
        next
    }
    /^Author: / {
        rest = substr($0, 9)
        at = index(rest, " <")
        current_author = (at > 0) ? substr(rest, 1, at - 1) : rest
        next
    }
    /^Date: / {
        split(substr($0, 6), parts, " ")
        current_date = parts[2] " " parts[3] " " parts[4] " " parts[5]
        next
    }
    /^diff --git a\// {
        rest = substr($0, 14)
        split(rest, halves, " b/")
        current_file = halves[1]
        next
    }
    /^\+/ && !/^\+\+\+/ {
        added = substr($0, 2)
        for (p = 1; p <= pat_count; p++) {
            if (match(added, pattern[p])) {
                matched = substr(added, RSTART, RLENGTH)
                masked = substr(matched, 1, 6) "...REDACTED"
                print pat_tier[p], label[p], current_commit, current_file, current_author, current_date, masked
                break
            }
        }
    }
' > "$findings_file"

finding_count=$(awk 'END { print NR }' "$findings_file")

if [[ "$finding_count" -eq 0 ]]; then
    echo "Scan complete: no credential-shaped strings found in history."
    exit 0
fi

sort -t$'\t' -k1,1r "$findings_file" -o "$findings_file"

case "$format" in
    table)
        high_n=$(grep -c $'^HIGH\t' "$findings_file" || true)
        med_n=$(grep -c $'^MEDIUM\t' "$findings_file" || true)
        low_n=$(grep -c $'^LOW\t' "$findings_file" || true)
        echo "=== Secret history scan ==="
        echo ""
        echo "Found $finding_count potential leak(s) — HIGH: $high_n, MEDIUM: $med_n, LOW: $low_n"
        echo ""
        printf "%-8s  %-24s  %-9s  %-30s  %-16s  %s\n" "Conf." "Type" "Commit" "File" "Author" "Match (redacted)"
        printf "%-8s  %-24s  %-9s  %-30s  %-16s  %s\n" "--------" "------------------------" "---------" "------------------------------" "----------------" "-----------------"
        while IFS=$'\t' read -r conf label commit file authorname date masked; do
            printf "%-8s  %-24s  %-9s  %-30s  %-16s  %s\n" "$conf" "$label" "$commit" "$file" "$authorname" "$masked"
        done < "$findings_file"
        echo ""
        echo "Next step: rotate any confirmed credential at its provider immediately."
        echo "History rewriting (filter-repo / force-push) is a separate, opt-in follow-up"
        echo "that this tool does not perform and does not recommend as a first response."
        ;;
    csv)
        echo "confidence,type,commit,file,author,date,matched"
        while IFS=$'\t' read -r conf label commit file authorname date masked; do
            printf '"%s","%s","%s","%s","%s","%s","%s"\n' "$conf" "$label" "$commit" "$file" "$authorname" "$date" "$masked"
        done < "$findings_file"
        ;;
    json)
        echo "{"
        printf '  "total_findings": %d,\n' "$finding_count"
        echo "  \"findings\": ["
        i=0
        while IFS=$'\t' read -r conf label commit file authorname date masked; do
            i=$((i + 1))
            sep=","
            [[ "$i" -eq "$finding_count" ]] && sep=""
            printf '    {"confidence": "%s", "type": "%s", "commit": "%s", "file": "%s", "author": "%s", "date": "%s", "matched": "%s"}%s\n' \
                "$conf" "$label" "$commit" "$file" "$authorname" "$date" "$masked" "$sep"
        done < "$findings_file"
        echo "  ]"
        echo "}"
        ;;
esac
