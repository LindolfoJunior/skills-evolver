---
name: lpbc_localization-toolkit
description: Set up, audit, fix, and validate internationalization and localization in application codebases. Use for Laravel/PHP, React, Next.js, Vue, TypeScript, JavaScript, Blade templates, i18next, next-intl, vue-i18n, Laravel lang files, JSON locale files, hard-coded UI strings, locale parity, placeholders, plurals, accessibility labels, metadata localization, validation messages, and localized error handling.
---

# Localization Toolkit

Implement or audit i18n in application codebases. Keep locale files consistent, replace raw user-facing strings with stable keys, and validate that formatting, accessibility, validation messages, and error messages work across target locales.

## Inputs

Clarify only what is necessary:

- Framework and routing model.
- Existing i18n library, if any.
- Target locales and default locale.
- Locale file format and location.
- Required quality level: draft, production, legal/regulated, or professionally reviewed.
- Whether SEO metadata, native dialogs, CLI prompts, or emails are in scope.

## Workflow

1. Inspect the current structure.
   - Identify framework, routes, locale files, and existing translation calls.
   - Detect whether strings are centralized, namespaced, or scattered.
2. Choose or confirm the i18n library.
   - Laravel: use the framework's built-in localization with `resources/lang`, `__()`, `trans()`, `@lang`, validation language lines, pluralization, and locale middleware.
   - React: commonly `react-i18next`.
   - Next.js: commonly `next-intl` or the project's existing approach.
   - Vue: commonly `vue-i18n`.
   - Prefer the existing project pattern over introducing a new library.
3. Define locale architecture.
   - Choose namespaces by product area, not by component noise.
   - Preserve placeholders exactly.
   - Use app formatters or `Intl` for dates, times, numbers, currency, and lists.
4. Replace user-facing strings.
   - Localize visible UI text, aria labels, placeholders, titles, empty states, validation messages, and error messages.
   - Do not expose raw `error.message` in UI. Map stable error codes to localized strings and log raw details separately.
5. Validate locale parity.
   - Use `scripts/i18n_audit.py` when JSON locale files and `t('key')` style calls are in scope.
   - Manually inspect dynamic keys such as `t(variable)` because static extraction cannot prove them.
6. Update tests.
   - Adjust visible-text assertions to the intended locale behavior.
   - Add regression checks for language switching, fallback, plurals, and localized errors when practical.

## Script

Run the audit script from the skill directory or copy it into a temporary work area:

```bash
python scripts/i18n_audit.py --src <src-root> --locale <path/to/en-US.json> --locale <path/to/pt-BR.json> --json
```

On Windows, use `python` or `py -3` if `python3` is unavailable. For this hub, run Python scripts through Document Lab when executing validation for a skill task.

The script reports:

- `used_keys`: translation keys found in source.
- `missing_by_locale`: keys used in code but absent from a locale.
- `unused_by_locale`: keys present in locale files but not statically detected.
- `parity_missing`: keys present in one locale but missing in another.

## Laravel Guidance

For Laravel projects:

- Use `resources/lang/<locale>/...php` for grouped application lines and `resources/lang/<locale>.json` for simple string-as-key translations when the project already follows that pattern.
- Prefer stable semantic keys such as `auth.failed`, `orders.status.paid`, or `validation.custom.cpf.required`.
- Replace Blade literals with `{{ __('namespace.key') }}` or `@lang('namespace.key')`.
- Use `trans_choice()` for pluralized text.
- Localize validation messages, mailables, notifications, policies, empty states, and API error responses.
- Set locale through middleware, user preference, route segment, subdomain, or session according to the project architecture.
- Validate fallback locale behavior in `config/app.php`.
- Keep API error payloads stable: return machine-readable error codes plus localized human text when needed.

The bundled audit script can statically detect common Laravel calls such as `__('key')`, `trans('key')`, `@lang('key')`, and `trans_choice('key', ...)`. It validates JSON locale files directly. PHP array locale files should still receive manual review because static parsing of arbitrary PHP arrays is intentionally conservative.

## Guardrails

- Do not add extra locales unless requested.
- Do not rename existing keys casually; preserve compatibility unless the project owner accepts migration.
- Keep brand, product, API, protocol, and command names untranslated unless the product already localizes them.
- Treat AI-generated translations as drafts for production copy.
- Check legal, medical, financial, and regulated wording with a qualified reviewer.
- Keep right-to-left layout work conditional on RTL locales.

## Deliverables

- i18n setup or migration plan.
- Locale files with matching key structure.
- Replaced UI strings using stable keys.
- Localized accessibility labels and error messages.
- Validation report from script and manual checks.
- Test updates or a list of test gaps.
