# Visual Target and Asset Planning

Two related stages: generate a reference image that anchors art direction, then plan and generate the actual asset set from it. Use `image-generation-toolkit` to choose and call the actual image-generation engine for both — this file covers what to ask for and how to plan around it, not which API to call.

## Stage 1 — Visual target

Generate a reference image of what the finished game looks like. It anchors art direction for the scaffold, asset planning, and every implementation task after it.

The image must look like an **in-game screenshot, not concept art**. Every distinct object visible in it becomes an asset requirement — implementation tasks must generate and place it. A beautiful atmospheric scene wastes budget when the asset step tries to reproduce effects the game won't actually have; a clean screenshot showing every game object at correct scale and position is what should drive the pipeline.

### Prompt rules

- **Enumerate every game object** — player character, each enemy type, obstacles, collectibles, projectiles, platforms, props — each with position and approximate size relative to the screen. Objects absent from the reference get forgotten downstream.
- **Reflect real technical constraints.** Planning a tiling background? Prompt a tiling-friendly composition. Sprites as separate layers? Show them as distinct objects against the background, not composited photorealism.
- **Don't prompt downgraded quality** ("lowpoly", "pixel art", "retro") expecting it to look more game-like — it doesn't; it just produces worse output. Prompt clean, sharp rendering with the actual composition needed.
- **Focus on the most important gameplay moment** — the frame that best shows spatial layout, core mechanic, and the camera perspective players see most.
- **Exclude effects you won't build.** Volumetric lighting, motion blur, depth of field, complex reflections, lens flares — skip unless the game actually implements them; otherwise they create asset requirements nobody can fulfill.
- **Show HUD/UI elements** with their screen position — health bar, score counter, minimap, inventory slots. These are implementation requirements too.

Write the resulting art direction into `ASSETS.md` as context for every asset prompt that follows — not as a literal prefix, but as the visual identity each per-asset prompt should translate appropriately.

## Stage 2 — Asset planning

### Identify visual elements

Read the reference image for composition (objects, proportions, environment, foreground vs. background layers). Cross-reference `STRUCTURE.md`'s asset hints and `PLAN.md`'s per-task "Assets needed" fields — reconcile both, since either may mention assets the other missed. Categorize into:

- **3D models** — characters, vehicles, key props, buildings; anything needing geometry
- **Textures** — ground, walls, UI backgrounds; flat materials that tile
- **Backgrounds** — sky panoramas, parallax layers, title screens, large scenic images
- **Animated sprites** — characters/objects with multiple actions (walk, attack, idle); plan the motion graph before generating

### Prioritize under a budget (time or cost)

Relative cost ordering, cheapest to most expensive, holds across providers even though absolute prices vary: simple texture/sprite < single character/prop reference image < full 3D model (image + mesh conversion) < animated sprite set (one reference frame, shared across every action, plus per-action generation). Prioritize by visual impact — what makes the game recognizable — and cut low-impact assets first if the budget is tight. Reserve some budget for retries.

### Backend/style selection

Use a precise, controllable mode where prompt fidelity matters most — reference images, character/3D-model references, animated sprite refs, backgrounds with exact layout. A faster/cheaper mode is fine for textures, simple objects, item kits, and simple scenic backgrounds (sky, clouds, abstract).

### Anchor → derivative technique for visual consistency

Identify which assets are **anchors** (generated first, reviewed) and which are **derivatives** (generated using the anchor as an input reference image, when the engine supports image-conditioned generation):

- **Style family** — one hero asset as input for the rest of the set (one enemy → all enemies, one tree → all vegetation)
- **Multiple views** — front view as input → side/back/¾ angle for 3D references or sprite variants
- **Variants** — base object as input → recolors, damaged versions, size variants
- **Scene coherence** — background as input when generating foreground props that should feel part of the same world

Generate anchors first, review, then fan out derivatives in parallel. Budget one retry per anchor, since derivatives amplify any problem in it.

### Animated sprites

One reference image anchors all actions for a character. **Loops** (idle, walk) repeat seamlessly, trimmed to the loop point. **One-shots** (attack, death) play once. **Chaining** — using the last frame of action A as the starting image for action B — maintains visual continuity and skips the pose step for the chained action; keep chains short (1–2 links deep), since each link drifts further from the reference. Prefer reference→pose→action for most actions; only chain when the transition genuinely needs positional continuity (e.g. walk→attack where stride pose matters).

Generation order: reference (once) → root actions in parallel → extract frames/trim loops → chained actions in parallel → extract → background-remove the whole batch if sprites need transparency.

### Common mistakes

- **Detailed image shrunk to a tiny display size** — a large generated image downscaled to 64px looks muddy. For small sprites: keep display size ≥128px where possible, generate a kit image with multiple objects sharing one canvas and crop, or prompt for bold simple forms (thick outlines, flat colors, exaggerated proportions).
- **Tiling texture used for a unique background** — don't tile a small repeating texture where the game needs one specific scenic image; generate the background at full target resolution instead.
- **Generating what should be drawn in code** — pure geometric primitives (solid-color health-bar rectangle, single-color ball, straight divider line) should be drawn procedurally. Anything with texture, detail, or artistic style — characters, backgrounds, terrain, icons — should use a generated asset even if code *could* approximate it; procedural vector art almost always looks worse.
- **Stretching one texture over a large area** — looks blurry; use a genuinely tileable texture or generate at higher resolution.
- **Local file paths where the engine/API needs a public URL** — some image-gen or reference-image APIs reject local paths outright (see `image-generation-toolkit`'s reference-image guidance); upload to project storage first when that applies.

### `ASSETS.md` output format

Every asset row **must** include a **Size** column — the intended in-game dimensions. Without it, implementers consistently scale backgrounds too small or sprites too tiny.

- **3D models:** target size in meters, e.g. `4m long` (car), `1.8m tall` (character)
- **Textures:** tile size in meters, e.g. `2m tile`
- **Backgrounds:** pixel dimensions to display at, e.g. `1920x1080 fullscreen`, note whether it fills the viewport or scrolls
- **Sprites:** display size in pixels in the game viewport (not source resolution), e.g. `64x64 px`

```markdown
# Assets

**Art direction:** <the art direction string>

## 3D Models
| Name | Description | Size | Image | Model |
|------|-------------|------|-------|-------|
| car | sedan with spoiler | 4m long | assets/img/car.png | assets/models/car.glb |

## Textures
| Name | Description | Size | Image |
|------|-------------|------|-------|
| grass | green meadow | 2m tile | assets/img/grass.png |

## Backgrounds
| Name | Description | Size | Image |
|------|-------------|------|-------|
| forest_bg | dense forest panorama | 1920x1080, fullscreen | assets/img/forest_bg.png |

## Sprites
| Name | Description | Size | Image |
|------|-------------|------|-------|
| coin | spinning gold coin | 64x64 px | assets/img/coin.png |

## Animated Sprites
### knight
**Reference:** `assets/img/knight_ref.png`
**Transitions:** idle ↔ walk, walk → attack → idle, walk → jump → land → idle

| Action | Type | Size | Duration | Start From | Frames Dir |
|--------|------|------|----------|------------|------------|
| idle | loop | 128x128 px | 2s | ref | assets/img/knight_idle/ |
| walk | loop | 128x128 px | 3s | ref | assets/img/knight_walk/ |
| attack | one-shot | 128x128 px | 2s | walk | assets/img/knight_attack/ |
```

After generating assets, go back to `PLAN.md` and add concrete asset assignments to each task that needs them — replace or augment its "Assets needed" field with an "Assets:" field listing the actual generated files and how to use them (e.g. `car GLB model — scale to 4m long`). Every generated file should end up assigned to the task that uses it; an asset may appear in multiple tasks.
