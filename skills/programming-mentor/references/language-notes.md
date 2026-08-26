# Cross-Language Notes: Python <-> JavaScript

A starting point for Cross-Language Bridging sessions between Python and JavaScript — the
pair that comes up most often. The goal of a table like this isn't exhaustive syntax
coverage (the learner can look that up); it's flagging where intuition from one language
will actively mislead in the other, since those are the bugs a bridging session should
pre-empt.

## Syntax bridge

| Concept | Python | JavaScript |
|---|---|---|
| Function | `def f(x):` | `function f(x) { }` or `const f = x => ...` |
| String interpolation | `f"{name} is {age}"` | `` `${name} is ${age}` `` |
| Block scope | indentation defines blocks | `{ }` defines blocks; `let`/`const` are block-scoped, `var` is not |
| List/array | `[1, 2, 3]` | `[1, 2, 3]` |
| Dict/object | `{"a": 1}` | `{a: 1}` |
| Iterate key+value | `for k, v in d.items():` | `for (const [k, v] of Object.entries(obj))` |
| Falsy values | `0`, `""`, `None`, `[]` (empty collections are falsy) | `0`, `""`, `null`, `undefined`, `NaN` — **empty array/object are truthy** |
| Equality | `==` compares value (already what you want) | `===` for value+type; plain `==` coerces types and surprises people (`0 == false` is `true`) |
| None/null | `None`, checked with `is None` | `null` vs `undefined` — two distinct "nothing" values |
| Default mutable arg | `def f(x, lst=None): lst = lst or []` — **`def f(x, lst=[])` is a trap**, the list is shared across calls | default parameters are evaluated fresh per call, no equivalent trap |
| Async | `async def f(): await g()` | `async function f() { await g(); }` — conceptually parallel |
| Class definition | `class Foo:` with `def __init__(self, ...)` | `class Foo { constructor(...) { } }` |

## False friends — where intuition actively misleads

1. **Truthiness of empty collections.** In Python, `[]` and `{}` are falsy — `if my_list:`
   is idiomatic for "non-empty." In JavaScript, `[]` and `{}` are both truthy — `if
   (myArray)` is always true regardless of contents; the check has to be `if
   (myArray.length)`. A learner moving from Python who writes `if (arr)` expecting an
   emptiness check will get a bug that only shows up with an empty array.
2. **`this` binding.** Python's `self` is always explicit and always means what it looks
   like it means. JavaScript's `this` depends on *how* a function is called — a regular
   function passed as a callback loses its intended `this`, while an arrow function
   captures `this` lexically from where it was defined. This is one of the most common
   sources of "works when I call it directly, breaks when I pass it as a callback" bugs.
3. **Mutable default arguments.** Python's default argument values are evaluated once, at
   function definition time — a mutable default (a list or dict) is silently shared and
   accumulates across calls. JavaScript has no equivalent trap; default parameters are
   evaluated fresh on every call. A Python learner should see this fail once on purpose.
4. **`==` vs `===`.** Python's `==` already does the sane thing (value equality, no implicit
   type coercion across unrelated types). JavaScript's `==` performs coercion that produces
   surprising results (`"" == false` is `true`); `===` is the one to default to, and a
   learner coming from Python needs to be told this explicitly rather than assuming `==`
   behaves the way it did back home.
5. **Two "nothing" values in JavaScript.** Python has one absence value (`None`).
   JavaScript has `null` (explicit absence) and `undefined` (never assigned / missing
   property) — `==` treats them as equal to each other but not to anything else, which is
   worth showing once rather than explaining abstractly.

## How to use this table in a session

Don't walk it top to bottom like a lecture. Let the learner's own code or exercise surface
which row is relevant, then explain that one row in context — a false friend lands much
better right after the learner has just tripped on it (or is about to) than as a preemptive
wall of text.
