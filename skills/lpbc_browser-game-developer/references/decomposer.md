# Risk Decomposition

Analyze the game for implementation risks and define verification criteria before building. Output is `PLAN.md`.

## Runtime limitations to check first

The game runs in the browser only, unless the project explicitly adds native/mobile packaging (Capacitor, Tauri, etc.) — don't assume it. Browser audio cannot autoplay before a user gesture: an interactive game can unlock audio on first input, but a passive presentation/demo video has no gesture and will be silent. If the brief assumes always-on audio in a recorded proof clip, drop that expectation and say so.

## Workflow

1. Read the reference image (see `visual-target-and-assets.md`) — camera angle, scene complexity, entity count, environment scope.
2. Read the game description for core technical requirements.
3. Scan for risks using the taxonomy below.
4. Define verification criteria — risk-specific, general, and final.
5. Write `PLAN.md`.

## Risk taxonomy — isolate these first

Features that fail unpredictably and produce ambiguous errors when mixed with the rest of the system:

- **Procedural generation** — terrain, levels, meshes, dungeon layouts
- **Procedural animation** — runtime bone manipulation, IK, ragdoll blending; motions jerk, blend weights fight, limbs overshoot
- **Sprite/character animations** — multi-direction movement, state transitions; almost always fail first pass (wrong frames for direction, transitions stutter or pop)
- **Complex vehicle physics** — wheel colliders, suspension, drifting, balance; physics plugin choice (Havok/Cannon/Ammo/Rapier) matters enough that the wrong one can derail the task
- **Custom shaders** — post-process effects, water, portals, dissolve/distortion materials
- **Runtime geometry** — destructible environments, CSG operations, mesh deformation, baked-on-demand vertex data
- **Dynamic navigation** — pathfinding that adapts to runtime obstacles, crowd simulation, flocking; real-time navmesh rebuild needs care regardless of engine
- **Complex camera systems** — third-person with collision avoidance, cinematic rail transitions, pointer-lock first-person, split-screen
- **Pointer lock / first-person controls** — the browser pointer-lock API needs a user gesture to engage and silently no-ops in some embed contexts (iframes, some preview tools)
- **Imported model pipelines** — animation retargeting, morph targets, skeleton mismatches, compression (draco/meshopt); resolve loader extensions before relying on an imported rig

Everything not on this list goes in the main build — no isolation needed.

## Verification criteria

Each task gets an inline **Verify** field — what to check after implementation.

**Risk tasks** target the exact failure mode (e.g., for animations: "every direction plays correct frames, transitions smooth, no pose snapping").

Whenever a requirement mentions smooth motion, state handoff (idle→walk, walk→attack, place/pickup, jump→land), or any runtime transition, the Verify line must name the specific transition to probe dynamically — a static "matches reference.png" check cannot see motion-timing bugs.

**Main build** combines cross-cutting checks with game-specific ones:
- Movement direction matches player input
- Animation direction matches movement direction
- Physics objects respond to gravity/collision
- UI readable, no overflow or overlap
- No missing textures or obvious fallback materials
- Game-specific checks (e.g., "enemies path around towers", "score increments on pickup")
- No browser console errors during the captured run
- Reference-image consistency (palette, scale, camera angle, visual density)
- A presentation proof bundle (screenshot or video) as the final deliverable

## `PLAN.md` output format

````markdown
# Game Plan: {Name}

## Risk Tasks

{Omit entirely if no risks identified.}

### 1. {Risk Feature}
- **Why isolated:** {what makes this algorithmically hard}
- **Approach:** {algorithmic strategy or key constraints — enough for the implementor to know *how*, not just *what*}
- **Verify:** {specific criteria targeting the failure mode}

## Main Build

{What to build — all routine systems. High-level, not implementation recipes.}

- **Assets needed:** {visual assets the game needs — type, approximate size, visual role. Omit if none.}
- **Verify:**
  - {General checks: movement/input/animation alignment, physics, UI, textures}
  - {Game-specific checks}
  - Gameplay flow matches game description
  - No visual glitches, clipping, or placeholder assets
  - No browser console errors during capture
  - Reference-image consistency: color palette, scale, camera angle, visual density
  - **Presentation proof bundle:** screenshot(s) or a short recorded gameplay clip
````

## What NOT to include

- Implementation details for routine features (risk tasks need algorithmic specificity; routine ones don't)
- Detailed technical specs for routine features
- Micro-tasks for routine features
- Untestable requirements
- Artificial boundaries between routine systems
