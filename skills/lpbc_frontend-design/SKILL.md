---
name: lpbc_frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill whenever the user asks to build, adjust, or restyle web components, pages, artifacts, or applications — websites, institutional/business/union sites, landing pages, dashboards, React components, HTML/CSS layouts — even if they don't say "design" explicitly. Trigger on requests in any language, including Portuguese phrasings like "crie/monte um site", "landing page", "página institucional", "ajuste o layout/tema/cores", "deixe o site mais bonito". Covers the full cycle — discovery, design spec, implementation, and pre-delivery verification — generating creative, polished code that avoids generic AI aesthetics AND the common production defects (distorted images, broken routing, inconsistent carousels, hardcoded colors, unreadable headers).
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics AND avoid the classic rework loop of production defects. It covers the full cycle: Discovery → Design Spec → Implementation → Verification → Delivery.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

**Golden rule**: a beautiful site that needs 10 rounds of fixes is a failed delivery. Aesthetic quality and production conventions carry equal weight.

## Regras aprendidas (promovidas)

- Sempre manter exemplos de redesign em validação integralmente no namespace isolado indicado, incluindo views, estilos e assets, sem modificar telas, rotas ou arquivos do projeto principal antes da autorização de implantação.
- Sempre esconder submenus e labels no breakpoint icon-only de sidebars recolhidas, porque accordions abertos podem vazar largura e cortar a area de trabalho mobile.
- Sempre revisar contraste, logos, labels e badges no tema escuro usando tokens semânticos de texto (`ink`/`on-brand`), nunca presumindo que um token visual como `white` continua branco, e validar variantes como arquivos públicos reais.
- Sempre calcular a reserva horizontal da topbar a partir da largura total e do deslocamento externo de controles da sidebar, porque considerar apenas o botão ainda deixa o título visualmente apertado.

## Phase 0 — Decomposition for Large Sites (multi-page builds)

For sites beyond a handful of pages, decompose before writing page code:

1. **Designer pass**: write the Phase 2 design spec (`design.md`) FIRST — tokens, section inventory, typography, asset manifest — before any component exists.
2. **Scaffold pass**: build the shared shell once — layout, Navbar, Footer, shared routing — and freeze it. Nothing downstream may edit these files without explicit sign-off.
3. **Page passes**: build each page against the frozen shell and the design spec, independently of the others. Because the shell contract is fixed, pages don't collide or drift.
4. **Merge & verify**: run Phase 5 verification across the assembled site, not per page — cross-page consistency (nav active-states, background rhythm, carousel pattern) only shows up once everything is together.

This sequencing is what keeps the strongest generative site-building pipelines from the two failure modes of ad hoc page-by-page work: shared files getting edited inconsistently, and design decisions drifting page to page. Only the sequencing is portable — any specific tooling (worktrees, sandbox paths, external version managers) is implementation detail, not the principle.

## Phase 1 — Discovery (before any code)

1. **Identify the entity and the audience.** For institutional/business sites, confirm WHO the organization is and WHO it serves before writing a single line of copy (e.g., an employers' union vs. a workers' union changes every word on the page). If ambiguous, ask — one question now saves a full rewrite later.
2. **Analyze references end to end.** If the user provides a reference site, browse it and scroll through ALL of it. Extract a section inventory (hero, about, services, achievements, stats, team, testimonials, news, partners, contact, footer) before deciding structure.
3. **Feed the site with real data.** If the client has existing sites or public presence, fetch/search for real facts (name, address, phones, leadership, founding date, logos). Never invent facts for a real organization when real ones are obtainable. If sources are offline, search the web for cached/secondary sources.
4. **Confirm locale requirements.** For Brazilian institutional sites, LGPD cookie consent and WhatsApp contact are defaults, not extras.

## Phase 2 — Design Spec (before components)

Write a short design document/spec FIRST, then implement against it. The spec must define:

- **Design tokens as CSS variables** (colors, fonts, radii, spacing scale). Components must NEVER hardcode hex values — retheming the entire site must mean editing one file. This is a hard rule.
- **Section inventory + background rhythm.** Define the ordered list of sections and their alternating background tokens (e.g., white/beige) in ONE data structure (array of sections with a background token). Reordering backgrounds = changing one line, never hunting colors across files.
- **Typography pairing.** A distinctive display font + refined body font (see Aesthetics).
- **Unified art direction for generated imagery.** Define ONE base photography-direction prompt (style, palette, lighting, mood) and derive every generated image from it. Team portraits share the same background and lighting. The site must look like it had one photographer, not a random stock mix.
- **Asset manifest with concrete animation parameters.** List every generated/sourced image in one table (file, prompt, page, dimensions). For each animated section, specify exact parameters (duration, easing, delay, distance) instead of vague descriptions like "fade in" — vague direction produces inconsistent motion across sections built at different times.

## Phase 3 — Aesthetics

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work — the key is intentionality, not intensity.

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise. Animate only GPU-cheap properties (`transform`, `opacity`) — animating `top`/`left`/`width`/`height` forces layout recalculation and drops frames. For high-frequency animation driven by scroll or drag, use `useMotionValue`/`useTransform` instead of `useState` — state-driven animation re-renders the component tree on every frame. Never mix a full animation engine (GSAP, Three.js) with Framer Motion in the same component tree; pick one per feature to avoid conflicting RAF loops.

  **Timing & easing reference** — pick from this table instead of guessing a duration:

  | Interaction | Duration | Easing |
  |---|---|---|
  | Button hover/press | 100–160ms | `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)` |
  | Tooltip | 125–200ms | `--ease-out` |
  | Dropdown/popover | 150–250ms | `--ease-out` |
  | Modal/drawer | 200–500ms | `--ease-out` on enter |
  | Any UI animation | 300ms hard ceiling | never `ease-in` alone — reads as sluggish |

  Move/morph transitions use `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)`. Never animate an entrance from `scale(0)` — start from `scale(0.95)` + `opacity: 0`. A popover/dropdown should visually originate from its trigger (`transform-origin` set to the trigger point); a centered modal is the deliberate exception. Prefer CSS `transition` over `@keyframes` for anything driven by dynamic state — a `transition` can reverse mid-flight if the state flips back, while a `@keyframes` animation restarts from zero. Deliberate/high-stakes actions (hold-to-confirm) can break the ceiling on purpose with asymmetric timing — slow, linear press (~2s) but fast cancel (~200ms ease-out) — the asymmetry itself communicates "this is serious, backing out is easy." Gate all non-essential motion behind `@media (prefers-reduced-motion: no-preference)`.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

## Phase 4 — Production Conventions

### Layout & hierarchy
- **Visible hierarchy**: when content has an importance hierarchy (president/VP above directors, featured news, etc.), it MUST be visually expressed — larger cards, higher position, distinct row. Never render hierarchical content as equal cards.
- **Section titles + subtitles left-aligned** by default on institutional sites (centered titles are the template smell).
- **Section CTAs** ("Ver mais" / "Ver todas") live at the END of the section, with consistent label and placement across all sections that link to inner pages.
- **Footer with column hierarchy**: the primary-action column (newsletter/contact) gets more width; link columns are narrow.
- **Navbar positioning is a contract, not a per-page choice**: default to `sticky top-0 z-50`. If `fixed` is required (e.g. for scroll-triggered transparency effects), the compensating top padding must live in the shared Layout, not duplicated per page — otherwise pages get inconsistent spacing under the fixed bar the moment a new page is added.

### Reusable patterns (build once, use everywhere)
- **One carousel component** for everything that rotates (testimonials, partners, associates, directors): responsive items-per-view, autoplay with configurable interval, pause on hover, infinite loop, visible navigation (arrows + page indicators, in the SAME pattern site-wide), clickable items, no edge blur that hurts readability, compact mobile variant.
- **One shared layout shell**: identical header/menu/footer across all pages. Inner pages use the solid header variant automatically.

### Images & media
- **Images never distort**: every content image gets fixed `aspect-ratio` + `object-fit: cover` + appropriate `object-position` (top-center for portraits). Featured/card images fill the card entirely (no whitespace); use gradient overlays for text legibility.
- **Brand logos in original color** — no grayscale filters by default. No redundant name text below a logo that already carries the brand. Consistent inner padding (~10px) inside logo cards.
- **Long text controlled**: `line-clamp` on cards, items-per-view by breakpoint, compact mobile typography.
- **SVG section dividers (waves/angles) never leak the previous section's background**: use two explicit variants (`position="top"` and `position="bottom"`), place them in normal document flow with a negative margin to overlap — never `position: absolute` inside `overflow: hidden`, which is what lets the wrong background peek through at the seam. The divider's fill color must match the section it flows INTO, not the one it's leaving. Mirroring with `rotate-180` also flips which side gets which color — verify the result, don't assume the flip is purely geometric.

### State & behavior (bug classes to prevent by design)
- **Header contrast guaranteed in EVERY state**: transparent-over-hero must have legible text there; solidify on scroll; inner pages always solid. Never white text over light background. Mobile menu button/panel must have a solid or blurred background readable over ANY section, including the hero.
- **Routing survives reload and deep links**: refresh (including hard refresh) and direct URLs must keep the user on the same page/section — never bounce to home.
- **Interactive cards navigate**: team cards → member detail page; news cards → article detail page; with "view all" listing pages.
- **Layout contract is a single choice, never mixed**: the shared layout either renders `{children}` (composition) or `<Outlet/>` (React Router nesting) — pick one pattern for the whole app. Mixing them (Layout expects `<Outlet/>` but App.tsx passes `{children}`, or vice versa) renders a blank page with no build error — a silent-failure bug class that is easy to introduce and hard to spot.

### Implementation (React/Vite specifics)
- **Assets are always imported as modules**, centralized in one file (e.g., `src/assets/siteAssets.ts`). NEVER hardcode public-root absolute paths (`/hero-bg.jpg`) for assets living in `src` — they silently vanish from the production build.
- **`min-h-[100dvh]` over `h-screen`** for full-viewport sections — `h-screen` ignores mobile browser chrome and causes content to be clipped or to scroll unexpectedly.
- **`import type` for type-only imports is mandatory**, not stylistic, when `verbatimModuleSyntax: true` is set (the modern Vite/TS default) — importing a type as a value fails the build, not just lint.
- **Sane `.gitignore` at scaffold time**: node_modules/, dist/, caches, logs, .env, IDE/OS files.
- **`npm run build` must pass** before any "done" claim — but build passing is necessary, not sufficient (see Phase 5).

### Mandatory UX for public sites
- **Contact forms**: field validation + anti-spam (honeypot and/or "I'm not a robot" check) by default.
- **Cookie consent banner (LGPD)** with accept/refuse, persisted choice — default for Brazilian institutional sites.
- **WhatsApp icon/button** next to phone numbers when the audience is Brazilian.

## Phase 5 — Verification & Delivery

Before declaring "done", run the pre-delivery checklist:

1. `npm run build` passes; no new lint errors in touched files.
2. **Visual inspection, desktop AND mobile**: open the running site and scroll through every section. Check specifically:
   - No distorted or cropped-wrong image; featured cards fully filled.
   - Header legible in all scroll states and on all pages; mobile menu readable over the hero.
   - Carousels: autoplay works, navigation visible and consistent, mobile cards readable.
   - Background rhythm matches the spec's section array.
   - Text lengths controlled on mobile.
3. **Routing test**: hard-refresh on an inner page and open a deep link — user must stay in place.
4. **Asset audit**: search for absolute image paths in `src` (must be zero); confirm all expected assets appear in the build output.
5. **Forms**: validation and anti-spam active; cookie banner persists the choice.

**Delivery format**: end each work cycle with the URL, a checklist of changes grouped (General / Desktop / Mobile), and the list of touched files. This lets the user audit and request the next batch efficiently.

Remember: Claude is capable of extraordinary creative work. Don't hold back on the aesthetic vision — but ship it with the discipline above, so it is right the first time.
