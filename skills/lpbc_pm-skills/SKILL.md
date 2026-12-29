---
name: "lpbc_pm-skills"
description: "Router/index for the 8 project-management skills bundled in this plugin (senior PM quant toolkit, scrum master, Jira/JQL, Confluence, Atlassian admin, Atlassian templates, meeting analyzer, team communications). Use when a PM request doesn't obviously match one skill and you need to pick the right one (e.g., 'our sprints feel off', 'audit our Jira permissions'). Bundles an Atlassian Remote MCP config (.mcp.json) for live Jira/Confluence access."
version: 2.9.0
author: Alireza Rezvani
license: MIT
tags:
  - project-management
  - jira
  - confluence
  - atlassian
  - scrum
  - agile
agents:
  - claude-code
  - codex-cli
  - openclaw
context: fork
---

# Project Management Skills — Router

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

## Route the request (deterministic)

Classify the goal with this skill's own router before answering. Do not eyeball
the map further down — that map is the fallback, not the first move.

```bash
python3 scripts/pm_goal_router.py --text "<the user's goal>" --output json
```

| Exit | `decision` | What to do |
|------|------------|------------|
| 0 | `ROUTE` | `route_to` names the sub-skill. Load its `SKILL.md` and follow its workflow. |
| 2 | `ASK` | Ask ONE clarifying question naming the listed candidates, with a recommended answer. Never guess silently. |
| 3 | `NO_SIGNAL` | The table has nothing to go on. Fall back to the map below; if that is also unclear, ask the user to restate the goal with the deliverable named. |

Two things the router is not. It is not an oracle: an explicit request ("use
`lpbc_<skill>`") wins over any score. And it is not a gate on scope — a goal
that belongs to another area goes to that area's orchestrator, not to a
Project Management lane that happens to score.

`python3 scripts/pm_goal_router.py --list-lanes` prints the table it decides on;
`--sample` runs the built-in smoke case. Regenerate the table after editing a
target skill's `description`:

```powershell
pwsh tools/area-routers/regen-area-routers.ps1 -Apply
```

## Delivery loop

Once routed, run the work as a bounded loop, per the contract in
[`lpbc_loop-library`](../lpbc_loop-library/SKILL.md):

**Observe → Choose → Act → Verify → Record → Repeat-or-stop.**

What that demands of a Project Management deliverable:

- **Observable gate.** Name, before acting, the check that says the step
  worked — a number, a file, a passing test. "Looks right" is not a gate.
- **Named terminal states.** Finish in one of: success, clean no-op, blocked,
  approval-required, exhausted, stagnated. An error or a spent budget is never
  reported as success.
- **A stop.** Every loop carries a user-set limit and a no-progress stop. Two
  passes with no change in the gate's reading means stop and report, not a
  third pass.
- **Fresh state.** Re-read the inputs at the top of each pass. Never decide a
  second pass from the first pass's memory of the data.
- **Approval before the irreversible.** Anything destructive, anything in
  production, anything financial, anything touching personal data, and any
  message leaving the organization waits for the user's explicit yes.
- **Separate the signal from the gate.** The thing that triggers a pass is not
  the thing that accepts it; verification is independent of the actor.
This plugin bundles **8 PM skills** (this router is the 9th folder under `project-management/skills/`). Each skill is self-contained. The bundled `.mcp.json` wires the Atlassian Remote MCP (`https://mcp.atlassian.com/v1/sse`, OAuth handled by Claude Code).

## Routing table

Match the request, then load `project-management/skills/<skill>/SKILL.md`. If multiple rows match, ask one clarifying question first.

| Request signals | Skill | Path |
|---|---|---|
| Project health, risk EMV, three-point estimates | senior-pm | `skills/lpbc_senior-pm/` |
| Sprint velocity, retro analysis, ceremony health | scrum-master | `skills/lpbc_scrum-master/` |
| JQL queries, Jira workflows, boards | jira-expert | `skills/lpbc_jira-expert/` |
| Confluence spaces, page structure, content audits | confluence-expert | `skills/lpbc_confluence-expert/` |
| User/permission/scheme administration | atlassian-admin | `skills/lpbc_atlassian-admin/` |
| Reusable Confluence/Jira templates | atlassian-templates | `skills/lpbc_atlassian-templates/` |
| Meeting transcripts, talk-time, action items | meeting-analyzer | `skills/lpbc_meeting-analyzer/` |
| Status updates, 3P updates, stakeholder comms | team-communications | `skills/lpbc_team-communications/` |

## Quick start

```bash
# Example: route a sprint-health request
cat project-management/skills/scrum-master/SKILL.md
ls project-management/skills/scrum-master/scripts/
```

## Rules

- Live Jira/Confluence operations go through the Atlassian Remote MCP (camelCase tool names such as `createJiraIssue`, `searchJiraIssuesUsingJql`, `createConfluencePage` — canonical list in `project-management/references/atlassian-mcp-tools.md`). Admin operations are NOT covered by the MCP — use admin.atlassian.com or the REST API per atlassian-admin.
- Route to exactly one skill, then follow that skill's workflow. This router ships no tools of its own.
