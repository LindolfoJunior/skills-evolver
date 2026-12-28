---
name: lpbc_browser-game-developer
description: Build or update a complete browser/canvas game (Babylon.js, or the same methodology adapted to Three.js/PixiJS/Phaser) from a natural-language brief, running a disciplined pipeline — visual target, risk decomposition, scaffold, gameplay architecture, asset planning, implementation, and visual verification. Use when the user wants a playable web game built end to end, not a native/mobile game (see game-developer for Unity/Unreal) and not a single canvas widget or animation (see frontend-design/canvas-design for those).
---

# Browser Game Developer

> **Antes de executar qualquer tarefa com esta skill, leia `LEARNINGS.md` nesta mesma pasta e aplique as lições ativas.**

Generate and evolve browser games from natural-language briefs using a staged, risk-first pipeline. The methodology is engine-agnostic; the concrete scaffold/architecture guidance below targets **Babylon.js + TypeScript + Vite**, the only engine this skill has fully verified — apply the same stages to Three.js, PixiJS, or Phaser with engine-appropriate substitutions (scene graph, loaders, physics plugin), and note in the project's `STRUCTURE.md` which engine was actually used.

## When to use / when not to use

- Use for a playable 2D/3D game that runs in the browser via canvas/WebGL, built or substantially extended from a brief.
- Not for native/mobile game engines (Unity, Unreal, Godot native) — see `lpbc_game-developer`.
- Not for a single decorative canvas animation, chart, or widget with no game loop — see `lpbc_frontend-design` or `lpbc_canvas-design`.
- Not for the image/video/asset generation mechanics themselves — see `lpbc_image-generation-toolkit` for choosing and calling an image-gen engine.

## Pipeline

```
User brief
  |
  +- Resume check: PLAN.md exists? -> read PLAN.md/STRUCTURE.md/MEMORY.md/ASSETS.md, skip to task execution
  |
  +- 1. Visual target      -> reference.png + art direction in ASSETS.md      (references/visual-target-and-assets.md)
  +- 2. Risk decomposition -> PLAN.md (risk tasks + main build + verify)      (references/decomposer.md)
  +- 3. Scaffold           -> project shell + STRUCTURE.md                    (references/scaffold.md)
  +- 4. Architecture       -> gameplay ownership stance, before writing code  (references/architecture.md)
  +- 5. Asset planning     -> what to generate, budget/priority, ASSETS.md    (references/visual-target-and-assets.md)
  +- 6. Implementation     -> risk slices first, then main build              (references/scene-generation.md)
  +- 7. Visual verification -> screenshot/video, trust the picture           (references/verification-and-quirks.md)
```

Read each reference file only when you reach that stage — this keeps the working context small on simple tasks and complete on complex ones.

## Non-negotiable rules

- **Risk-first.** Identify features that fail unpredictably before touching the main build (procedural generation/animation, custom shaders, vehicle physics, dynamic navigation, complex cameras, imported rig pipelines — full taxonomy in `references/decomposer.md`). Isolate and verify those first; everything else is routine.
- **Visual proof, not code proof.** A passing type-check or build is not evidence the game works. Verify every visible requirement from a browser screenshot or recorded gameplay video. When code and the captured media disagree, trust the media.
- **Art direction comes from a reference image**, generated before scaffolding assets — every object visible in it becomes an asset requirement downstream. Skipping this step (shipping only flat placeholder colors, or a mismatched asset set) is a pipeline failure, not a shortcut.
- **State files carry continuity across sessions**: keep `PLAN.md` (tasks + verify criteria), `STRUCTURE.md` (architecture reference), `MEMORY.md` (discoveries/quirks/what worked), and `ASSETS.md` (asset manifest with in-game sizes) in the project root, and update them as you go — not just at the end.
- **Use whichever image-generation engine the project already has** (see `lpbc_image-generation-toolkit`) for the visual target and asset generation — this skill does not prescribe a specific image API.

## Quick reference

| Stage | Reference | Read when |
|---|---|---|
| Risk taxonomy, verification criteria, `PLAN.md` template | `references/decomposer.md` | Right after the reference image exists |
| Project shell, hot-reload contract, `STRUCTURE.md` template | `references/scaffold.md` | Before or right after decomposition |
| Gameplay ownership model (objects own engine nodes, not the reverse) | `references/architecture.md` | Before writing any gameplay code |
| Scene module layout, update loop, camera/input/UI patterns | `references/scene-generation.md` | When creating or replacing the playable scene |
| Art direction reference image, asset budget/priority, anchor→derivative technique, `ASSETS.md` template | `references/visual-target-and-assets.md` | Before generating any asset |
| Browser/engine gotchas, screenshot/video verification, stop conditions | `references/verification-and-quirks.md` | Before writing code, and before calling anything "done" |

## React/canvas integration

If the game is embedded inside a React host (rather than a bare Vite shell), the imperative engine (Babylon/Three/Pixi) must be guarded against React StrictMode's double-effect in dev, or you get two engine instances on one canvas — see the "StrictMode Double-Mounts Imperative Engines" pattern in `lpbc_react-expert`'s `references/hooks-patterns.md` rather than duplicating it here.
