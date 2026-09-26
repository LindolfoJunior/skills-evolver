# Blameless Wording

A blameless postmortem is a choice made sentence by sentence, not a disclaimer at the top of the document. The most common failure mode is a technically-blameless intro paragraph followed by a timeline and root-cause section that names individuals as the cause anyway.

## Wording checklist

| Avoid | Use instead |
|---|---|
| "Alice's mistake caused..." | "The change process lacked a step that would have caught X, which led to..." |
| "Should have checked but didn't" | "The current process does not include a check for X" |
| "Carelessness/negligence caused..." | "The absence of an automated safeguard left risk X uncaught during manual operation" |
| "Irresponsible action" | "The operations SOP did not cover scenario X" |
| "[Name] forgot to..." | "The deployment checklist does not require confirming X" |
| "Human error" as a root cause | Keep going — human error is never level-5; ask what safeguard should have caught it |

## Where it slips even in well-intentioned drafts

- **The timeline** — an event description like "Bob restarted the wrong service" reads as blame even in an otherwise blameless document. Rewrite as "the wrong service was restarted" or name the ambiguity that made the mistake possible ("the two services have similar names in the deploy tool").
- **Direct quotes from chat/incident channel logs** — pasting a raw Slack message that says "ugh I broke prod again" into the timeline imports blame-flavored language wholesale. Paraphrase the factual content instead.
- **The "what needs improvement" section** — this section is the easiest place to accidentally write "the on-call was slow to respond" instead of "the escalation path took N minutes to reach a responder with the right access; investigate why."

## Verification checklist before sharing the document

- [ ] Every sentence uses system/process language, not personal blame
- [ ] Every timeline entry is backed by data (logs, metrics, configs), not recollection
- [ ] The root cause names a systemic gap, not an individual's error
- [ ] Every action item is SMART (Specific, Measurable, Assignable, Realistic, Time-bound)
- [ ] The document has been read by everyone named as a responder, before wider distribution

If a responder reads the document and feels named-and-blamed despite passing this checklist, the checklist missed something — treat that as signal to revise, not as the responder being oversensitive.
