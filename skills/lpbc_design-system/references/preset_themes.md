# Theme Presets (Fast-Start Shortcut)

For a user with no defined brand yet, skip the 10-question interactive wizard and apply one of these presets via chained `--set` flags. Every preset still runs through `brand_palette_validator.validate()` on save — a preset is a starting point, not an exemption from the WCAG AA gate. Font pairs are drawn from the already-vetted list in `typography_pairing.md`; colors are chosen to pass AA against a near-white/near-black bg the deriver will pick automatically.

## Presets

| # | Name | `brand.primary` | `brand.accent` | Heading / Body | `design_style` | Use case |
|---|---|---|---|---|---|---|
| 1 | Technical Neutral | `#0A1628` | *(derive)* | Inter / Inter | `technical` | Engineering specs, API docs, internal wikis |
| 2 | Editorial Serif | `#1F2A1E` | `#B8763E` | Playfair Display / Lora | `editorial` | Long-form narrative, magazine-style reports |
| 3 | Adobe Source System | `#1A2540` | `#2F6FED` | Source Serif 4 / Source Sans 3 | `editorial` | Coherent editorial system, whitepapers |
| 4 | Minimal Reference | `#111111` | `#5B5B5B` | Inter / Source Sans 3 | `minimal` | Sparse reference docs, changelogs |
| 5 | IBM Technical | `#161616` | `#0F62FE` | IBM Plex Sans / IBM Plex Sans | `technical` | Documentation-grade technical writing |
| 6 | Engineering Notebook | `#0D1117` | `#58A6FF` | JetBrains Mono / Inter | `technical` | Runbooks, terminal-adjacent content |
| 7 | Warm Long-Read | `#2B2418` | `#C4622D` | Merriweather / Open Sans | `editorial` | Blog posts, long-form reading |
| 8 | Playful Marketing | `#1B1035` | `#FF6B35` | Playfair Display / Inter | `playful` | Landing-adjacent marketing content, launch notes |
| 9 | Deep Ocean Technical | `#0B2233` | `#00B8D9` | Inter / Source Sans 3 | `technical` | SaaS product docs, dashboards |
| 10 | Slate Minimal | `#1E293B` | `#0EA5E9` | Inter / Inter | `minimal` | Internal tools, admin-facing docs |

## Applying a preset

```bash
# Preset 3 — Adobe Source System
python3 markdown-html/skills/design-system/scripts/onboard.py \
  --set brand.primary=#1A2540 \
  --set brand.accent=#2F6FED \
  --set typography.heading_font="Source Serif 4" \
  --set typography.body_font="Source Sans 3" \
  --set design_style=editorial

# Confirm it passed WCAG AA and inspect the derived tokens
python3 markdown-html/skills/design-system/scripts/config_loader.py --show
```

Leave `brand.accent` unset (omit the flag) on presets marked *(derive)* — the validator hue-shifts and lightens `brand.primary` into a coherent companion automatically, per the existing onboarding default.

## Choosing a preset vs. running the wizard

Use a preset when the user has no brand kit and just wants to move — pick the closest use case above. Run the full interactive wizard whenever the user has an actual brand HEX, logo, or company name to capture; presets deliberately skip `company_name` and `logo_url`, which stay empty until set separately with `--set company_name=... --set logo_url=...`.
