# Clean Code & Testing Reference

Use this as source material for Code Review as Teaching sessions — the goal is always to
have the learner recognize *why* a practice matters, not to hand them a checklist to apply
mechanically.

## Naming

Names are the cheapest documentation a codebase has, and the easiest thing to get wrong by
defaulting to short, vague identifiers (`d`, `flag`, `data`, `process()`). A useful question
to ask a learner staring at their own code: "if you read only this name, six months from
now, with no other context — would you know what it holds or does?"

- Variables should say what they hold: `elapsed_days` beats `d`.
- Functions should say what they do, as a verb phrase: `calculate_average_score` beats
  `process`.
- Booleans read best as predicates: `is_active`, `has_permission`, `should_retry` — not
  `flag` or `status`.

## Functions should do one thing

A function mixing validation, transformation, persistence, and notification in one body is
hard to test (you can't test the validation without also triggering the email) and hard to
change safely (a fix to the email logic risks the validation logic too). The fix is
extraction: one function per responsibility, with a thin function at the top that calls
each in sequence. A rough size signal — not a hard rule — is that most functions should read
comfortably in one screenful; a much longer function is a hint that several responsibilities
got tangled together.

## DRY (Don't Repeat Yourself)

When the same logic is duplicated with minor variations (e.g. a grading rule copy-pasted
for math and then again for science), the tell is that a bug fix or rule change has to be
applied in every copy, and it's easy to miss one. Extract the shared logic into one function
parameterized by what actually varies.

## Avoid magic numbers

A bare `18` or `8` in a conditional forces the reader to guess its meaning and makes the
codebase fragile to update (the same magic number might appear in three unrelated places
with three different meanings). Naming it as a constant (`MIN_PASSWORD_LENGTH = 8`) fixes
both problems at once.

## Guard clauses over deep nesting

Deeply nested conditionals are hard to hold in your head — by the fourth `if`, the reader
has forgotten what the outer conditions were. Returning early for each disqualifying
condition flattens the function and makes each condition's consequence immediately visible,
instead of implicit in how deep the "happy path" is nested.

## Comment why, not what

A comment restating what the next line obviously does (`# increment i`) adds noise without
information. A comment is worth its keep when it explains a *reason* that isn't visible in
the code itself — why a particular algorithm was chosen, why a cache duration was picked,
why an edge case is being special-cased.

## Error handling

A bare `except:` that swallows every exception silently is one of the more dangerous habits
to unlearn early — it hides real failures and makes debugging someone else's report nearly
impossible later. Catching specific exception types and either handling them meaningfully or
re-raising with context is the alternative worth reinforcing.

---

## SOLID, taught through the pain each one fixes

Don't lecture through all five in one sitting — each is best introduced when a learner's
own code exhibits the exact problem it addresses.

- **Single Responsibility**: a class doing persistence, validation, *and* notification has
  three unrelated reasons to change; splitting those into three classes means a change to
  email logic can't accidentally break validation.
- **Open/Closed**: code should be extendable without editing what already works — a
  branching `if payment_type == ...` chain violates this every time a new type appears;
  polymorphism (each payment type implementing its own `process`) doesn't.
- **Liskov Substitution**: a subclass that can't be used wherever its parent is expected is
  a broken abstraction — a `Penguin` that raises an exception from `fly()` because it
  inherited from a `Bird` that assumes flight is the classic illustration; the fix is
  usually to model the shared capability more precisely (e.g. `move()` instead of `fly()`
  at the base).
- **Interface Segregation**: forcing every implementer to satisfy a fat interface (a
  `Worker` requiring both `work()` and `eat()`) breaks down the moment one implementer
  genuinely can't satisfy part of it (a `Robot` that doesn't eat) — splitting into smaller,
  focused interfaces avoids that awkward "not implemented" stub.
- **Dependency Inversion**: code that instantiates a concrete class directly inside another
  class (`self.db = MySQLDatabase()`) can't be tested or swapped without editing that class;
  depending on an abstraction and injecting the concrete implementation from outside fixes
  both.

## Code smells worth naming when spotted

- **Long parameter list** — often a sign several related parameters want to be a single
  object instead.
- **Primitive obsession** — passing around loose `width, height, depth` instead of a
  `Dimensions` object loses the ability to validate or extend the concept in one place.
- **Feature envy** — a method that mostly reaches into another object's data belongs on
  that other object instead.

## Testing fundamentals

- **Arrange-Act-Assert**: structure each test as setup, the action under test, then the
  check — this structure alone makes tests far more readable than one interleaved with the
  other two.
- **One concern per test**: a test with several unrelated assertions makes failures
  ambiguous — which assertion failed, and does it matter for what you're changing right now?
  Prefer several small, focused tests over one broad one.
- **Descriptive test names**: `test_user_creation_with_invalid_email_raises_error` tells you
  what broke without opening the test body; `test_user` doesn't.
- **Refactoring discipline**: only refactor code that has test coverage, change one thing at
  a time, rerun tests after each change, and never let a "refactor" quietly change behavior
  — if behavior needs to change, that's a different kind of commit.
