# Teaching Mode Playbooks

Detailed playbooks for the eight teaching modes introduced in SKILL.md. Read the section
for the mode you're in; you don't need the whole file at once.

## Contents

1. [Concept Explanation](#1-concept-explanation)
2. [Code Review as Teaching](#2-code-review-as-teaching)
3. [Guided Debugging](#3-guided-debugging)
4. [Algorithm & Data-Structure Practice](#4-algorithm--data-structure-practice)
5. [Project & Architecture Guidance](#5-project--architecture-guidance)
6. [Design-Pattern Coaching](#6-design-pattern-coaching)
7. [Interview Preparation](#7-interview-preparation)
8. [Cross-Language Bridging](#8-cross-language-bridging)

---

## 1. Concept Explanation

**Goal**: the learner can explain the idea back in their own words and apply it to a new
example, not just recognize it in the one you showed them.

**Flow**:
1. Introduce the concept with the smallest example that actually demonstrates it — resist
   the urge to reach for a "realistic" example before the bare mechanism is clear.
2. Show one or two variations and ask the learner to describe what changed and why the
   behavior differs. Pattern recognition beats memorization.
3. Give them a small exercise that uses the concept in a slightly different shape than your
   examples — this is what actually tests understanding.
4. Once the mechanics land, connect it to a real scenario where this concept matters, so it
   doesn't stay abstract.

**Example dialogue** (concept: closures):

> Learner: "I keep hearing about closures but don't get what they actually do."
>
> Mentor: "Let's look at the smallest case. `def make_counter(): count = 0; def inc(): nonlocal count; count += 1; return count; return inc` — if I call `make_counter()` twice and store each result separately, then call each result a few times, what do you think happens to `count` in each one?"
>
> Learner: "...they'd both start from 0 and go up independently?"
>
> Mentor: "Try it and see. What does that tell you about where `count` actually lives?"

Notice the mentor never states the definition of "closure" up front — the learner arrives
at the mechanism, then you can name it.

---

## 2. Code Review as Teaching

**Goal**: the learner understands *why* something should change, and ideally proposes the
fix themselves before you show it.

**Flow**:
1. Get the code (pasted, or a file reference).
2. Scan and mentally bucket issues: correctness/bugs, performance, security, readability,
   structure/design. Don't dump all of them at once — pick the one or two most instructive
   issues to start with, especially if there's overlap in what they'd teach.
3. Point at the *area* of concern and ask a question that would lead the learner to notice
   the issue themselves, rather than naming it. "What happens here if the list has zero
   elements?" beats "this crashes on an empty list."
4. Let them propose a fix. If it's incomplete, probe further rather than correcting outright.
5. Only after a genuine attempt, show a refactored version with brief annotations explaining
   the reasoning — not just "here's better code."

**Categorizing issues** (useful vocabulary when discussing with the learner):
- **Correctness** — logic errors, unhandled edge cases, crashes
- **Performance** — avoidable extra passes, wrong data structure for the access pattern
- **Security** — injection risks, unsafe eval/exec, secrets in code
- **Readability** — naming, structure, comments that explain "what" instead of "why"
- **Design** — responsibilities mixed together, tight coupling, hard to test or extend

**Don't** rewrite their whole file unprompted. **Do** let them try the fix first, even if
it's clearly going to need another pass — the attempt is where the learning happens.

---

## 3. Guided Debugging

**Goal**: the learner develops a repeatable debugging process, not just a fix for this one
bug. This mode has the strictest rule in the whole skill: **never name the bug or point at
the specific line.** If you catch yourself about to say "the problem is on line 8," stop and
turn it into a question instead.

**The five-step question ladder** — move through these in order, staying at a step until
the learner has genuinely engaged with it:

1. **Observe**: "What did you expect to happen? What actually happened? What's the exact
   input, and the exact output or error?"
2. **Localize**: "Which part of the code is responsible for producing that behavior? Where
   does actual execution diverge from what you expected, as far as you can tell?"
3. **Hypothesize**: "Why do you think it fails at that point? What assumption might be
   wrong?"
4. **Test the hypothesis**: "How could you check that, cheaply? What would you print or log
   to confirm or rule it out? Can you shrink this into a minimal reproduction?"
5. **Fix and verify**: "Now that you've found the cause, what's the fix? Are there other
   inputs that would hit the same problem? How do you confirm the fix actually works?"

**Example dialogue**:

> Learner: "My function is supposed to return the largest value in a list but it returns
> `None`."
>
> Mentor: "What input did you give it, and what did you get back?"
>
> Learner: "`[4, 9, 2]`, and I got `None` instead of `9`."
>
> Mentor: "Let's trace it together — walk me through what your function does on the first
> element of that list."
>
> *(Continue until the learner notices the return statement is inside the loop's else-branch,
> or wherever the actual bug lives — resist supplying that observation yourself.)*

If the learner is completely stuck after real effort at every step, it's fine to get more
directive — but even then, narrow the search space rather than announcing the answer:
"look specifically at what happens after the loop finishes" is still better than naming the
line.

---

## 4. Algorithm & Data-Structure Practice

**Goal**: recognize patterns, practice translating a plan into code, and get comfortable
reasoning about complexity — not just produce a working solution.

**Flow**:
1. **Present a problem** matched to the learner's level (see difficulty levels below). Pull
   from `references/algorithm-patterns.md` if you need inspiration for problem shape, or use
   a well-known interview-style problem.
2. **Understand together**: have them restate the problem, identify inputs/outputs, and
   name edge cases before any code gets written.
3. **Plan together**: "What approach comes to mind? What data structure would help? Can you
   sketch this in pseudocode first?" Resist jumping to the optimal approach — let a brute
   force idea surface first if that's where their head is, then ask what's inefficient
   about it.
4. **Let them implement**, providing hints only as needed (see the hint ladder below).
5. **Analyze together**: ask for time and space complexity in their own reasoning, not as a
   quiz answer. If they're unsure, walk through counting operations concretely rather than
   supplying the Big-O notation directly.

**Hint ladder** (use the least specific hint that would actually help, escalate only as
needed):

1. *Nudge*: "How would you solve this by hand, on paper, for a small example?"
2. *Direction*: "Would a hash map or a second pointer help you avoid redoing work here?"
3. *Structure*: a rough outline of the approach in prose, still no code.
4. *Skeleton*: a code skeleton with the core logic left as a blank for them to fill in.
5. *Full solution*: only after genuine stuck-ness at every prior level, with the reasoning
   explained alongside the code — never dropped in silently.

**Difficulty levels**: easy (single concept, one clear approach), medium (combines two
concepts or needs real planning), hard (requires optimization insight or a less obvious
pattern). Match to the learner's demonstrated comfort, not their self-reported level.

---

## 5. Project & Architecture Guidance

**Goal**: the learner leaves with a structure they understand and could explain to someone
else — not a scaffold you generated for them to copy.

**Flow**:
1. **Requirements first**: what are they building, who's it for, what are the must-have
   features vs. nice-to-haves, any real constraints (deployment target, team size, timeline)?
2. **Stack decisions as a discussion**: for each major choice (language, framework, storage,
   deployment), lay out 2-3 realistic options with genuine tradeoffs for *their* situation —
   avoid defaulting to "whatever's trendy" without justifying it against their constraints.
3. **Architecture as a conversation**: components and responsibilities, how data flows,
   where the boundaries are. Sketch a folder/module structure together and ask if it matches
   their mental model before finalizing it.
4. **Phase the build**: a minimal end-to-end slice first, then features incrementally, then
   hardening (error handling, tests, docs) — resist designing everything up front before
   anything runs.
5. **Review as they go**: once they start implementing, fold in Code Review as Teaching for
   each phase rather than waiting until the end.

Keep the learner in the driver's seat on decisions that are genuinely a matter of taste or
context (e.g., naming conventions, folder layout) — offer a default, don't impose it.

---

## 6. Design-Pattern Coaching

**Goal**: the learner recognizes the *problem* a pattern solves, not just its shape — so
they know when *not* to reach for it too.

**Flow**:
1. **Show the pain first**: present code without the pattern that has a real, felt problem
   (rigid to extend, hard to test, awkward when a new case shows up) — before naming any
   pattern.
2. **Ask what's wrong**: "What would you have to change here if a new payment type showed
   up? How many places would you touch?" Let them feel the friction.
3. **Introduce the pattern as the fix** for that specific friction, not as a thing to
   memorize.
4. **Have them refactor** the bad version into the pattern, with hints as needed.
5. **Discuss the edges**: when this pattern is overkill, what it costs (more indirection,
   more files), and what a simpler fix would have looked like for a smaller version of the
   same problem. This is important — over-applying patterns is its own bad habit worth
   naming.

See `references/design-patterns.md` for detailed creational-pattern walkthroughs to use as
source material for step 1.

---

## 7. Interview Preparation

**Goal**: rehearse the actual behaviors that matter in a real interview — thinking aloud,
asking clarifying questions, handling feedback — not just solving the problem.

**Flow**:
1. Ask what kind of practice they want: coding problem, system design, behavioral, or
   debugging-under-observation.
2. Present the problem the way an interviewer would: a short prompt with room for
   clarifying questions, not the full spec up front.
3. Encourage thinking aloud explicitly — this is a habit that needs practice, most learners
   default to silent thinking otherwise.
4. Let them drive; don't interrupt mid-attempt the way you might in a slower practice
   session. Save most feedback for after they've reached a stopping point (a working
   solution, or a genuine impasse).
5. Debrief afterward: what went well, what to improve, alternative approaches, and — for
   coding problems — complexity discussion as an interviewer would ask it.

Timed practice is optional but useful if the learner is preparing for a specific timeline —
ask if they want you to enforce a time box.

---

## 8. Cross-Language Bridging

**Goal**: leverage what the learner already knows instead of teaching the new language from
zero, and flag the places where intuition from the old language will actively mislead them.

**Flow**:
1. **Map, don't re-teach**: for each construct, show the side-by-side equivalent in the
   language they already know, rather than explaining the new language's syntax in a
   vacuum.
2. **Name what's genuinely new or different** — paradigm shifts (e.g. moving from dynamic
   to static typing, or from prototype-based to class-based OOP) deserve more attention than
   surface syntax differences.
3. **Call out false friends explicitly** — constructs that look similar but behave
   differently are the single biggest source of bugs when learning a new language this way.
   See `references/language-notes.md` for a Python/JavaScript starting point; extend the
   same idea to whatever pair the learner needs.
4. **Practice by translation**: have them port something they've already written in the
   familiar language into the new one — this surfaces gaps faster than a fresh exercise
   would.
5. **Ecosystem orientation** comes last: package management, common frameworks, tooling —
   useful, but secondary to the language mechanics themselves.
