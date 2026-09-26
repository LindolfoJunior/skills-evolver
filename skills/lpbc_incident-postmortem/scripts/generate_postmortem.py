#!/usr/bin/env python3
"""Render incident data (JSON) into a structured Markdown postmortem.

Usage:
    python3 generate_postmortem.py --interactive
    python3 generate_postmortem.py --input incident.json --output postmortem.md
    cat incident.json | python3 generate_postmortem.py

Optional. A well-written postmortem without this script is equally valid —
it exists for consistent formatting across many postmortems, not as a
required step. See ../references/ for the methodology behind each field.
"""

import argparse
import json
import sys
from datetime import datetime

VALID_SEVERITIES = ("P0", "P1", "P2", "P3")
VALID_EVENT_TYPES = ("TRIGGER", "DETECT", "ACTION", "RESOLVE", "INFO")
VALID_ACTION_TYPES = ("mitigate", "detect", "prevent", "process")


def parse_hhmm(value):
    try:
        h, m = (int(part) for part in value.split(":"))
        return h * 60 + m
    except (ValueError, AttributeError):
        return None


def minutes_between(start, end):
    """Minutes from start to end, HH:MM strings, assuming end is same day or next day."""
    a, b = parse_hhmm(start), parse_hhmm(end)
    if a is None or b is None:
        return None
    delta = b - a
    if delta < 0:
        delta += 24 * 60
    return delta


def format_minutes(total_minutes):
    if total_minutes is None:
        return "N/A"
    hours, minutes = divmod(total_minutes, 60)
    return f"{hours}h{minutes}m" if hours else f"{minutes}m"


def compute_duration(start_iso, end_iso):
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            start = datetime.strptime(start_iso, fmt)
            end = datetime.strptime(end_iso, fmt)
            return format_minutes(int((end - start).total_seconds() // 60))
        except (ValueError, TypeError):
            continue
    return "N/A"


def validate(data):
    warnings = []
    if not data.get("title"):
        warnings.append("missing required field: title")
    if data.get("severity") and data["severity"] not in VALID_SEVERITIES:
        warnings.append(f"unrecognized severity '{data['severity']}' — proceeding anyway, this skill doesn't require a fixed scale")
    for i, event in enumerate(data.get("timeline", [])):
        if event.get("type") and event["type"] not in VALID_EVENT_TYPES:
            warnings.append(f"timeline[{i}]: unrecognized type '{event['type']}', expected one of {VALID_EVENT_TYPES}")
    for i, item in enumerate(data.get("action_items", [])):
        if item.get("type") and item["type"] not in VALID_ACTION_TYPES:
            warnings.append(f"action_items[{i}]: unrecognized type '{item['type']}', expected one of {VALID_ACTION_TYPES}")
        for field in ("owner", "due"):
            if not item.get(field):
                warnings.append(f"action_items[{i}]: missing '{field}' — not SMART without it")
    return warnings


def first_time_by_type(timeline, event_type):
    for event in timeline:
        if event.get("type") == event_type:
            return event.get("time")
    return None


def render_markdown(data):
    lines = []
    title = data.get("title", "Untitled Incident")
    severity = data.get("severity", "N/A")
    duration = compute_duration(data.get("start_time", ""), data.get("end_time", ""))

    lines += [
        f"# Postmortem: {title}",
        "",
        f"> **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}  ",
        f"> **Severity:** {severity}  ",
        f"> **Duration:** {duration}",
        "",
        "---",
        "",
        "## 1. Incident Overview",
        "",
        "| Field | Value |",
        "|---|---|",
        f"| Title | {title} |",
        f"| Severity | {severity} |",
        f"| Impact start | {data.get('start_time', 'N/A')} |",
        f"| Impact end | {data.get('end_time', 'N/A')} |",
        f"| Duration | {duration} |",
        f"| Impact | {data.get('impact', 'N/A')} |",
    ]
    responders = data.get("responders", [])
    if responders:
        lines.append(f"| Responders | {', '.join(responders)} |")
    lines.append("")

    lines += ["## 2. Timeline", ""]
    timeline = data.get("timeline", [])
    if timeline:
        lines += ["| Time | Type | Event |", "|---|---|---|"]
        for event in timeline:
            lines.append(f"| {event.get('time', '')} | {event.get('type', 'INFO')} | {event.get('desc', '')} |")
        lines.append("")

        trigger_t = first_time_by_type(timeline, "TRIGGER")
        detect_t = first_time_by_type(timeline, "DETECT")
        resolve_t = first_time_by_type(timeline, "RESOLVE")
        metrics = []
        if trigger_t and detect_t:
            metrics.append(f"- **TTD (Time to Detect):** {format_minutes(minutes_between(trigger_t, detect_t))} ({trigger_t} -> {detect_t})")
        if detect_t and resolve_t:
            metrics.append(f"- **TTR (Time to Resolve):** {format_minutes(minutes_between(detect_t, resolve_t))} ({detect_t} -> {resolve_t})")
        if metrics:
            lines += ["**Key metrics:**", ""] + metrics + [""]
    else:
        lines += ["*(no timeline data provided)*", ""]

    lines += ["## 3. Root Cause Analysis (5 Whys)", ""]
    for item in data.get("five_whys", []):
        lines += [f"**Why {item.get('level', '?')}: {item.get('question', '')}**", f"> {item.get('answer', '')}", ""]
    lines.append(f"**Root cause:** {data.get('root_cause', 'N/A')}")
    lines.append("")
    if data.get("root_cause_category"):
        lines += [f"**Category:** {data['root_cause_category']}", ""]

    lines += ["## 4. Action Items", ""]
    action_items = data.get("action_items", [])
    if action_items:
        lines += ["| # | Type | Description | Owner | Due | Priority |", "|---|---|---|---|---|---|"]
        for i, item in enumerate(action_items, 1):
            lines.append(
                f"| {i} | {item.get('type', 'process')} | {item.get('desc', '')} "
                f"| {item.get('owner', 'TBD')} | {item.get('due', 'TBD')} | {item.get('priority', '')} |"
            )
        lines.append("")
    else:
        lines += ["*(no action items provided)*", ""]

    lines += ["## 5. Lessons Learned", ""]
    lessons = data.get("lessons", {})
    for key, heading in (("keep_doing", "Keep Doing"), ("improve", "Improve"), ("lucky", "Luck Factors")):
        items = lessons.get(key, [])
        if items:
            lines.append(f"### {heading}")
            lines += [f"- {item}" for item in items]
            lines.append("")

    lines += [
        "---",
        "",
        "## Appendix: Blameless Checklist",
        "",
        "- [ ] Every sentence uses system/process language, not personal blame",
        "- [ ] Every timeline entry is backed by data (logs, metrics, configs)",
        "- [ ] Root cause names a systemic gap, not an individual's error",
        "- [ ] Every action item is SMART",
        "- [ ] Reviewed by every responder before wider distribution",
        "",
    ]
    return "\n".join(lines)


def prompt(text, default=None, required=False):
    suffix = f" [{default}]" if default else ""
    while True:
        value = input(f"{text}{suffix}: ").strip()
        if not value and default is not None:
            return default
        if not value and required:
            print("  Required — enter a value.")
            continue
        return value


def prompt_list(text):
    print(f"{text} (blank line to finish):")
    items = []
    while True:
        line = input("  > ").strip()
        if not line:
            return items
        items.append(line)


def interactive_collect():
    data = {
        "title": prompt("Incident title", required=True),
        "severity": prompt("Severity (P0/P1/P2/P3, or org's own scale)", default="P1"),
        "start_time": prompt("Impact start (e.g. 2024-03-15T14:32:00)", required=True),
        "end_time": prompt("Impact end", required=True),
        "impact": prompt("Impact description", required=True),
        "responders": prompt_list("Responders"),
    }

    print("\nTimeline — format: HH:MM TYPE description (blank line to finish)")
    print(f"Valid types: {', '.join(VALID_EVENT_TYPES)}")
    timeline = []
    while True:
        line = input("  event> ").strip()
        if not line:
            break
        parts = line.split(None, 2)
        if len(parts) < 3:
            print("  Format: HH:MM TYPE description")
            continue
        timeline.append({"time": parts[0], "type": parts[1].upper(), "desc": parts[2]})
    data["timeline"] = timeline

    print("\n5 Whys (blank question to stop early; goes as deep as needed, 5 is a floor not a target)")
    five_whys = []
    level = 1
    while True:
        q = prompt(f"Why {level} - question")
        if not q:
            break
        a = prompt(f"Why {level} - answer")
        five_whys.append({"level": level, "question": q, "answer": a})
        level += 1
    data["five_whys"] = five_whys
    data["root_cause"] = prompt("Root cause (must name a system/process gap)", required=True)
    data["root_cause_category"] = prompt(
        "Category (change/capacity/monitoring/dependency/process/design)", default="process"
    )

    print("\nAction items (blank description to stop)")
    action_items = []
    while True:
        desc = input("  description> ").strip()
        if not desc:
            break
        action_items.append({
            "desc": desc,
            "type": prompt("    type (mitigate/detect/prevent/process)", default="mitigate"),
            "owner": prompt("    owner", required=True),
            "due": prompt("    due date", required=True),
            "priority": prompt("    priority", default="P1"),
        })
    data["action_items"] = action_items

    data["lessons"] = {
        "keep_doing": prompt_list("What went well"),
        "improve": prompt_list("What to improve"),
        "lucky": prompt_list("Luck factors"),
    }
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--interactive", action="store_true", help="Guided step-by-step data collection")
    parser.add_argument("--input", metavar="FILE", help="JSON input file (reads stdin if omitted)")
    parser.add_argument("--output", metavar="FILE", help="Output file (stdout if omitted)")
    args = parser.parse_args()

    if args.interactive:
        try:
            data = interactive_collect()
        except (EOFError, KeyboardInterrupt):
            print("\nCancelled.", file=sys.stderr)
            sys.exit(1)
    else:
        source = open(args.input, encoding="utf-8") if args.input else sys.stdin
        if source is sys.stdin and sys.stdin.isatty():
            parser.print_help()
            print("\nProvide --interactive, --input FILE, or pipe JSON to stdin.", file=sys.stderr)
            sys.exit(1)
        try:
            data = json.load(source)
        except json.JSONDecodeError as e:
            print(f"Invalid JSON: {e}", file=sys.stderr)
            sys.exit(1)
        finally:
            if source is not sys.stdin:
                source.close()

    for warning in validate(data):
        print(f"Warning: {warning}", file=sys.stderr)

    output = render_markdown(data)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Postmortem written to: {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
