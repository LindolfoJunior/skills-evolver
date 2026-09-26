# Ubiquitous Language / Domain Glossary

Before drawing service or module boundaries, capture the domain's ubiquitous
language. Terminology drift — the same word covering two concepts, or two
words covering the same concept — is a leading cause of boundaries drawn in
the wrong place: a "Customer" that silently means both "authenticated user"
and "billing account" will eventually split a bounded context down the middle
of a table.

## When to Use

- Designing microservices or a modular monolith where module boundaries
  should follow domain concepts, not technical layers
- Requirements gathering surfaces the same term used inconsistently by
  different stakeholders
- Reviewing an existing architecture where module names don't obviously map
  to a single domain concept

## Process

1. **Scan requirements and stakeholder input** for domain-relevant nouns,
   verbs, and concepts (not technical/infrastructure terms).
2. **Identify problems**:
   - Same word used for different concepts (ambiguity)
   - Different words used for the same concept (synonym redundancy)
   - Vague or overloaded terms
3. **Propose a canonical glossary** — pick one term per concept, opinionated.
4. **Feed boundaries back into design** — each cohesive group of terms is a
   candidate module/service boundary; cross-group references are candidate
   integration points.

## Output Format

```md
## Order lifecycle

| Term        | Definition                                              | Aliases to avoid      |
| ----------- | -------------------------------------------------------- | --------------------- |
| **Order**   | A customer's request to purchase one or more items       | Purchase, transaction |
| **Invoice** | A request for payment sent to a customer after delivery  | Bill, payment request |

## Relationships

- An **Invoice** belongs to exactly one **Customer**
- An **Order** produces one or more **Invoices**

## Flagged ambiguities

- "account" was used to mean both **Customer** and **User** — these are
  distinct concepts: a **Customer** places orders, while a **User** is an
  authentication identity that may or may not represent a **Customer**.
```

## Rules

- **Be opinionated.** When multiple words exist for the same concept, pick
  the best one and list the others as aliases to avoid.
- **Flag conflicts explicitly**, with a clear recommendation, rather than
  quietly picking one and hoping it sticks.
- **Only include terms domain experts care about.** Skip module/class names
  and generic programming concepts (array, function, endpoint) unless they
  carry domain-specific meaning.
- **Keep definitions to one sentence.** Define what a term IS, not what it
  does.
- **Group into multiple tables** when natural clusters emerge (by subdomain,
  lifecycle, or actor). One table is fine if the whole domain is cohesive —
  don't force groupings that don't exist.
- **A term that spans two proposed module boundaries is a signal**, not
  a coincidence — either the boundary or the term is wrong. Resolve which
  before finalizing the architecture.

## Maintenance

Terminology understanding shifts as a project evolves. Re-run this pass when
requirements change materially, and before finalizing service/module
boundaries late in the design — new terms surfaced late are exactly the ones
most likely to reveal a boundary drawn in the wrong place.
