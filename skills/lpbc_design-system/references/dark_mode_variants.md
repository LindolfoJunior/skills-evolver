# Dark Mode Variant (Optional Extension)

**This does not add automatic light/dark switching to any converter.** Layout palette stays single-mode per onboarding — see `SKILL.md` Non-goals. This document exists for the one legitimate case: a project that wants a *second, deliberately-chosen* dark set of the same 12 tokens, toggled by something outside this skill's scope (e.g. a manually-added `<html data-theme="dark">` switch on a docs site).

## Why re-derive instead of invert

Naively inverting lightness (`L → 100 - L` in HSL) on the light-mode palette produces washed-out, low-contrast dark themes — the accent that passed WCAG AA against a light `--md-bg` will not automatically pass against a dark one. Each token must be re-derived against the new background and re-validated, not flipped.

## Derivation rule

Starting from the same `brand.primary` / `brand.accent` HEX values captured at onboarding, re-run the same derivation logic in `brand_palette_validator.derive_palette()` with a dark-mode anchor instead of the light one:

| Token | Light-mode source | Dark-mode derivation |
|---|---|---|
| `--md-bg` | Primary if dark, near-neutral if vibrant | Fixed near-black anchor (`hsl(220, 15%, 9%)` default), never derived from a vibrant primary — a vibrant bg at low lightness reads as muddy, not dark-themed |
| `--md-surface` | Bg ± 4-6% luminance | Bg **+** 4-6% luminance (lighter than bg, not darker — dark UIs layer light-on-dark) |
| `--md-border` | Bg ± 8-12% luminance | Bg + 8-12% luminance |
| `--md-text` | Near-black on light bg | Off-white (`hsl(0, 0%, 94%)` default), never pure `#fff` — pure white on dark bg vibrates and fatigues the eye at body-text size |
| `--md-text-muted` | `rgba(text, 0.68)` | Same formula, new `--md-text` |
| `--md-accent` | Primary if vibrant, hue-shifted lighter if dark | Re-run `_ensure_link_contrast()`-style walk: lighten the same hue until it clears 4.5:1 against the new dark `--md-bg` — do not reuse the light-mode accent value directly |
| `--md-accent-soft` | `rgba(accent, 0.14)` | Same formula, new `--md-accent` |
| `--md-code-bg` | Bg ± 4-5% luminance | Bg + 4-5% luminance |
| `--md-link` | Iteratively walked to 4.5:1 on bg | Re-walk independently against the dark bg — do not assume the light-mode link hue survives |
| `--md-link-hover` | Link ± 6-8% luminance | Link + 6-8% luminance |
| `--md-success` / `--md-warn` | Green/amber anchored, luminance-matched to light bg | Re-anchor luminance to the dark bg so the semantic hue stays legible without glowing |

## Validation

Run `brand_palette_validator.validate()` twice — once per mode — before shipping a dark variant. A palette that passes AA in light mode carries no guarantee for its dark counterpart; they are two independent contrast checks against two independent backgrounds.

```bash
python3 .../brand_palette_validator.py --primary "#FF6B35" --accent "#00D4AA" --bg "#161A20"
```

## Scope reminder

This produces a second static palette, not a runtime switcher. Wiring `prefers-color-scheme` or a toggle button into a specific converter's output is project-specific work outside this skill — the skill's job stops at "here are 12 additional validated tokens."
