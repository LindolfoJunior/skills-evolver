#!/usr/bin/env bash
# Rank files by how often they change and how much churn (added/removed
# lines) they accumulate across a repository's commit history.
#
# High commit-touch counts point at unstable areas of the codebase: files
# that keep getting revisited are either genuinely volatile (fast-moving
# business logic) or a sign the module's boundaries are wrong and changes
# keep spilling into it. Line churn adds a second dimension — a file with
# many commits but low churn per commit (config, generated files, lockfiles)
# is a different risk profile than one with few commits but each one huge.
set -euo pipefail

repo="."
top_n=20
since=""
until_date=""
author=""
format="table"

print_usage() {
    cat <<'USAGE'
Usage: hotspot-churn.sh [OPTIONS]

Rank files by commit frequency and line churn to surface unstable, high-risk
areas of a Git repository's history.

Options:
  --repo PATH        Path to the git repository (default: current directory)
  --top N            Number of files to report (default: 20)
  --since DATE       Only consider commits on or after DATE (e.g. 2024-01-01)
  --until DATE       Only consider commits on or before DATE
  --author PATTERN   Restrict to commits whose author matches PATTERN
  --format FORMAT    table | csv | json (default: table)
  -h, --help         Show this help text
USAGE
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --repo) repo="$2"; shift 2 ;;
        --top) top_n="$2"; shift 2 ;;
        --since) since="$2"; shift 2 ;;
        --until) until_date="$2"; shift 2 ;;
        --author) author="$2"; shift 2 ;;
        --format) format="$2"; shift 2 ;;
        -h|--help) print_usage; exit 0 ;;
        *) echo "Error: unknown option '$1'" >&2; exit 1 ;;
    esac
done

if ! git -C "$repo" rev-parse --git-dir >/dev/null 2>&1; then
    echo "Error: '$repo' is not a git repository" >&2
    exit 1
fi

if ! [[ "$top_n" =~ ^[0-9]+$ ]] || [[ "$top_n" -lt 1 ]]; then
    echo "Error: --top must be a positive integer" >&2
    exit 1
fi

case "$format" in
    table|csv|json) ;;
    *) echo "Error: --format must be table, csv, or json" >&2; exit 1 ;;
esac

log_args=(log --no-merges --numstat --pretty=format:'@@COMMIT@@')
[[ -n "$since" ]] && log_args+=(--since="$since")
[[ -n "$until_date" ]] && log_args+=(--until="$until_date")
[[ -n "$author" ]] && log_args+=(--author="$author")

# One pass over the whole log instead of one `git log` invocation per
# candidate file: a per-file loop does not scale past a few hundred files
# on a repo with real history. Binary files report "-" for add/del in
# --numstat and are skipped since churn on them isn't meaningful.
ranked=$(git -C "$repo" "${log_args[@]}" -- 2>/dev/null | awk -F'\t' -v OFS='\t' '
    /^@@COMMIT@@$/ {
        for (f in seen_in_commit) commits[f]++
        delete seen_in_commit
        next
    }
    NF == 3 && $1 != "-" {
        file = $3
        additions[file] += $1
        deletions[file] += $2
        seen_in_commit[file] = 1
        next
    }
    END {
        for (f in seen_in_commit) commits[f]++
        for (f in commits) print commits[f], additions[f], deletions[f], f
    }
' | sort -t$'\t' -k1,1rn | head -n "$top_n") || true

if [[ -z "$ranked" ]]; then
    echo "No matching commit history found for the given filters." >&2
    exit 0
fi

total=$(printf '%s\n' "$ranked" | wc -l | tr -d ' ')

case "$format" in
    table)
        printf "%-6s  %-9s  %-16s  %s\n" "Rank" "Commits" "Lines (+/-)" "File"
        printf "%-6s  %-9s  %-16s  %s\n" "------" "---------" "----------------" "----"
        rank=0
        while IFS=$'\t' read -r commits add del file; do
            rank=$((rank + 1))
            printf "%-6s  %-9s  %-16s  %s\n" "$rank" "$commits" "+${add}/-${del}" "$file"
        done <<< "$ranked"
        echo ""
        echo "Showing top $total hotspot file(s)."
        echo "Interpretation: high commits + high churn = refactor candidate;"
        echo "cross-check against test coverage before treating a hotspot as safe."
        ;;
    csv)
        echo "rank,commits,additions,deletions,file"
        rank=0
        while IFS=$'\t' read -r commits add del file; do
            rank=$((rank + 1))
            printf '%d,%d,%d,%d,"%s"\n' "$rank" "$commits" "$add" "$del" "$file"
        done <<< "$ranked"
        ;;
    json)
        echo "["
        rank=0
        while IFS=$'\t' read -r commits add del file; do
            rank=$((rank + 1))
            sep=","
            [[ "$rank" -eq "$total" ]] && sep=""
            printf '  {"rank": %d, "commits": %d, "additions": %d, "deletions": %d, "file": "%s"}%s\n' \
                "$rank" "$commits" "$add" "$del" "$file" "$sep"
        done <<< "$ranked"
        echo "]"
        ;;
esac
