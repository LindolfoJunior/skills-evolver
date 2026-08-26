# Design Pattern Reference: Creational Patterns

Each pattern below is written in the "feel the pain first" order described in
`references/teaching-modes.md` mode 6 — show the learner the friction the bad version
causes before naming the pattern that fixes it. Structural and behavioral patterns
(Adapter, Decorator, Facade, Strategy, Observer, Command, and architectural patterns like
MVC or Repository) aren't detailed here, but teach them the same way: friction first, name
second, then discuss when the pattern would be overkill.

## Singleton

**The pain**: something that should exist exactly once (a config object, a connection
pool, a logger) instead gets instantiated multiple times, and callers can't tell which
instance is "the real one" or whether state is shared.

```python
class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
```

Every call to `AppConfig()` now returns the same object. **Use it for**: loggers, config,
connection pools. **Don't use it for**: anything that's really just a handful of stateless
functions — a plain module already gives you "one shared thing" without the ceremony, and
without the global-state downside (harder to test, hidden coupling between unrelated code
that touches the same singleton).

## Factory

**The pain**: client code has a growing `if/elif` chain picking which class to instantiate,
and every time a new variant is added, that chain has to be found and edited.

```python
class AnimalFactory:
    _registry = {"dog": Dog, "cat": Cat, "bird": Bird}

    @staticmethod
    def create(kind):
        cls = AnimalFactory._registry.get(kind.lower())
        if cls is None:
            raise ValueError(f"Unknown animal type: {kind}")
        return cls()
```

Adding a new animal now means adding a registry entry, not touching a branching chain —
this is the Open/Closed Principle in action (open to extension, closed to modification).
**Don't use it** when there's really only one concrete type and no variation coming — that's
premature abstraction, not a factory.

## Abstract Factory

**The pain**: you need whole *families* of related objects to stay consistent with each
other (e.g. a light-theme button must always pair with a light-theme checkbox, never a dark
one), and passing the theme choice around manually is error-prone.

An abstract factory defines a `create_button()` / `create_checkbox()` pair; concrete
factories (`LightThemeFactory`, `DarkThemeFactory`) implement both consistently, and client
code depends only on the abstract factory interface — never picks concrete classes itself.
**Use when** there's more than one product family that must vary together. If there's only
one family, this is Factory, not Abstract Factory.

## Builder

**The pain**: a constructor has so many optional parameters that call sites become
unreadable, error-prone (easy to pass booleans in the wrong order), and painful to extend.

```python
class QueryBuilder:
    def __init__(self):
        self._parts = []

    def select(self, *cols):
        self._parts.append(f"SELECT {', '.join(cols)}")
        return self

    def where(self, condition):
        self._parts.append(f"WHERE {condition}")
        return self

    def build(self):
        return " ".join(self._parts)
```

Chained, fluent calls (`QueryBuilder().select("id").where("age > 18").build()`) read like a
sentence instead of a wall of positional arguments. **Use when** construction genuinely has
many optional steps; **don't use it** for a class with two or three parameters — that's just
a constructor.

## Prototype

**The pain**: creating a new object is expensive (heavy setup, external calls) but you often
need many objects that are *almost* identical to one you already have.

```python
import copy

class GameEntity:
    def clone(self):
        return copy.deepcopy(self)
```

Clone the expensive-to-build object and tweak the copy, instead of rebuilding from scratch.
**Use when** creation cost is real and objects are naturally "based on" an existing one
(game entities, document templates). **Don't use it** for cheap, simple objects — shallow
copying or just calling the constructor again is simpler.

---

## Pattern selection at a glance

| Pattern | Reach for it when... |
|---|---|
| Singleton | exactly one instance must exist and be globally reachable |
| Factory | the concrete type to instantiate isn't known until runtime |
| Abstract Factory | whole families of related objects must vary together |
| Builder | construction has many optional steps or parameters |
| Prototype | creation is expensive and you need near-copies |

## Anti-patterns worth naming explicitly

- **Singleton-izing everything**, including stateless utility functions that would be a
  plain module with no downside.
- **The "god factory"** that creates every unrelated object in the system through one class
  — split by concern instead (a `UserFactory`, a separate `OrderFactory`, etc.).
- **Reaching for a pattern before there's a real problem** — a factory for a class with
  exactly one implementation and no plausible second one is just indirection. The tell is
  always the same: is there an actual pain being solved, or is this pattern-for-pattern's-sake?
