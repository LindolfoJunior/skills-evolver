#!/usr/bin/env bash
# Summarize who actually wrote the code in a repository (or a subtree of
# it): commit share, line churn, and last-active date per contributor.
#
# This is meant to route review requests and "who should I ask about this"
# questions to the person with the most context on a file or directory —
# not to rank people or assign blame. A single dominant author on a module
# usually means faster, better-informed reviews if that person is looped
# in; it is a bus-factor signal, not a performance signal. Treat a name
# that never shows up in recent activity as a sign the area may be
# under-maintained, not as a judgment about the person.
set -euo pipefail

repo="."
sub_path=""
top_n=10
since=""
format="table"

print_usage() {
    cat <<'USAGE'
Usage: code-ownership.sh [OPTIONS]

Report contributor share (commits, line churn, last activity) for a
repository or a subtree of it, to help route reviews to the right person.

Options:
  --repo PATH        Path to the git repository (default: current directory)
  --path SUBPATH     Limit the analysis to this file or directory
  --top N            Number of contributors to report (default: 10)
  --since DATE       Only consider commits on or after DATE (e.g. 2024-01-01)
  --format FORMAT    table | csv | json (default: table)
  -h, --help         Show this help text
USAGE
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --repo) repo="$2"; shift 2 ;;
        --path) sub_path="$2"; shift 2 ;;
        --top) top_n="$2"; shift 2 ;;
        --since) since="$2"; shift 2 ;;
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

log_args=(log --no-merges --numstat --date=short --pretty=format:'@@COMMIT@@%x09%aN%x09%ad')
[[ -n "$since" ]] && log_args+=(--since="$since")

path_args=()
[[ -n "$sub_path" ]] && path_args=(-- "$sub_path")

# Single pass over history, keyed by author, instead of one `git log
# --author=...` call per contributor: that approach re-walks the whole
# history once per person and gets slow fast on an active repo. Since git
# log is reverse-chronological, the first commit date seen for an author
# is already their most recent one.
report=$(git -C "$repo" "${log_args[@]}" "${path_args[@]}" 2>/dev/null | awk -F'\t' -v OFS='\t' '
    /^@@COMMIT@@/ {
        current_author = $2
        commits[current_author]++
        if (!(current_author in last_seen)) last_seen[current_author] = $3
        next
    }
    NF == 3 && $1 != "-" {
        additions[current_author] += $1
        deletions[current_author] += $2
        next
    }
    END {
        for (a in commits) {
            printf "%s\t%d\t%d\t%d\t%s\n", a, commits[a], additions[a]+0, deletions[a]+0, last_seen[a]
        }
    }
')

# A separate, lightweight pass (no --numstat) just to get the commit total
# for the scope — cheap compared to the numstat walk above. Counted with
# awk's NR (not `wc -l`) because `git log --pretty=format` omits the
# trailing newline after the last commit, which would otherwise undercount
# by exactly one.
total_commits=$(git -C "$repo" log --no-merges --pretty=format:'%H' \
    ${since:+--since="$since"} "${path_args[@]}" 2>/dev/null | awk 'END { print NR }')

if [[ -z "$report" ]]; then
    echo "No matching contribution history found." >&2
    exit 0
fi

ranked=$(printf '%s\n' "$report" | sort -t$'\t' -k2,2rn | head -n "$top_n") || true
total_shown=$(printf '%s\n' "$ranked" | wc -l | tr -d ' ')
[[ "$total_commits" -eq 0 ]] && total_commits=1

scope_label="."
[[ -n "$sub_path" ]] && scope_label="$sub_path"

case "$format" in
    table)
        echo "Code ownership — scope: $scope_label"
        echo ""
        printf "%-6s  %-22s  %-8s  %-7s  %-16s  %s\n" "Rank" "Contributor" "Commits" "Share" "Lines (+/-)" "Last active"
        printf "%-6s  %-22s  %-8s  %-7s  %-16s  %s\n" "------" "----------------------" "--------" "-------" "----------------" "-----------"
        rank=0
        while IFS=$'\t' read -r author commits add del last; do
            rank=$((rank + 1))
            pct=$(awk -v c="$commits" -v t="$total_commits" 'BEGIN { printf "%.1f", (c / t) * 100 }')
            printf "%-6s  %-22s  %-8s  %-7s  %-16s  %s\n" "$rank" "$author" "$commits" "${pct}%" "+${add}/-${del}" "$last"
        done <<< "$ranked"
        echo ""
        echo "Total commits in scope: $total_commits | showing top $total_shown contributor(s)."
        echo "Use this to route reviews to whoever has the most context, not to rank people."
        ;;
    csv)
        echo "rank,author,commits,percentage,additions,deletions,last_active"
        rank=0
        while IFS=$'\t' read -r author commits add del last; do
            rank=$((rank + 1))
            pct=$(awk -v c="$commits" -v t="$total_commits" 'BEGIN { printf "%.1f", (c / t) * 100 }')
            printf '%d,"%s",%d,%s,%d,%d,%s\n' "$rank" "$author" "$commits" "$pct" "$add" "$del" "$last"
        done <<< "$ranked"
        ;;
    json)
        echo "{"
        printf '  "scope": "%s",\n' "$scope_label"
        printf '  "total_commits": %d,\n' "$total_commits"
        echo "  \"contributors\": ["
        rank=0
        while IFS=$'\t' read -r author commits add del last; do
            rank=$((rank + 1))
            pct=$(awk -v c="$commits" -v t="$total_commits" 'BEGIN { printf "%.1f", (c / t) * 100 }')
            sep=","
            [[ "$rank" -eq "$total_shown" ]] && sep=""
            printf '    {"rank": %d, "author": "%s", "commits": %d, "percentage": %s, "additions": %d, "deletions": %d, "last_active": "%s"}%s\n' \
                "$rank" "$author" "$commits" "$pct" "$add" "$del" "$last" "$sep"
        done <<< "$ranked"
        echo "  ]"
        echo "}"
        ;;
esac
