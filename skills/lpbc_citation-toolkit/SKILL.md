---
name: lpbc_citation-toolkit
description: Format, parse, convert, detect, and validate academic citations and bibliographies in APA, MLA, IEEE, and Harvard styles. Use when the user asks to fix references, convert bibliography style, check citation formatting, process references in batch, normalize structured citation metadata, or produce a clean reference list for academic or technical writing.
---

# Citation Toolkit

Use this skill to work with academic citations and reference lists. Prefer structured metadata when available, because citation text parsing is inherently imperfect.

## Capabilities

- Format structured citation JSON as APA, MLA, IEEE, or Harvard.
- Parse common citation text into structured fields.
- Convert citation text from one supported style to another.
- Detect likely citation style.
- Validate required fields and obvious format issues.
- Batch-process reference lists from files.

## Supported Styles

- APA 7th edition.
- MLA 9th edition.
- IEEE.
- Harvard.

## Workflow

1. Identify the requested operation: format, parse, convert, detect, check, or batch process.
2. Prefer structured inputs with fields such as `authors`, `year`, `title`, `journal`, `volume`, `issue`, `pages`, `publisher`, `doi`, `url`, and `entry_type`.
3. If the user provides free-form references, parse them first and review uncertain fields before formatting.
4. Preserve DOI, URL, page ranges, author order, capitalization intent, and publication year.
5. Run the script for deterministic formatting when the task involves multiple references or exact output.
6. Manually review outputs for style-guide nuances that automated parsing may miss.

## Script

Use `scripts/citation_formatter.py`.

Format structured data:

```bash
python scripts/citation_formatter.py format --style apa --data "{\"authors\":[\"Smith, John A.\"],\"year\":\"2024\",\"title\":\"AI Methods\",\"journal\":\"Journal of AI\",\"volume\":\"5\",\"issue\":\"1\",\"pages\":\"1-10\",\"entry_type\":\"article\"}"
```

Convert citation text:

```bash
python scripts/citation_formatter.py convert --to ieee "Smith, J. A. (2024). AI Methods. Journal of AI, 5(1), 1-10."
```

Check a citation:

```bash
python scripts/citation_formatter.py check --style apa "Smith, J. A. (2024). AI Methods. Journal of AI, 5(1), 1-10."
```

Detect style:

```bash
python scripts/citation_formatter.py detect "[1] J. A. Smith, \"AI Methods,\" Journal of AI, vol. 5, no. 1, pp. 1-10, 2024."
```

On Windows, use `python` or `py -3` if `python3` is unavailable. For this hub, run Python scripts through Document Lab when executing validation for a skill task.

## Structured Citation Fields

Common fields:

- `authors`: list of names. Prefer `"Last, First"` format.
- `year`: publication year.
- `title`: title of the work.
- `journal`: journal or periodical name.
- `volume`, `issue`, `pages`: article details.
- `publisher`, `city`, `edition`: book details.
- `doi`, `url`, `accessed_date`: online identifiers.
- `entry_type`: `article`, `book`, `chapter`, or `webpage`.

## Guardrails

- Do not claim perfect style-guide compliance for edge cases. Automated formatting is a strong first pass, not a replacement for journal-specific instructions.
- Preserve source metadata; do not invent missing authors, dates, DOIs, pages, publishers, or URLs.
- If parsing is uncertain, report the ambiguous fields and ask for clarification or provide a marked assumption.
- Do not change citation style when the user asked only for grammar or copy editing.
- For legal, medical, academic submission, or publisher-specific requirements, verify against the target venue's style instructions.

## Deliverables

- Clean formatted citation or bibliography.
- Conversion table from original to target style when useful.
- Validation report listing errors, warnings, and uncertain fields.
- Structured JSON output when the user needs data for automation.
