# Project Scaffold

Create or refresh a TypeScript + Vite project shell for the chosen engine (Babylon.js by default; substitute Three.js/PixiJS/Phaser equivalents). This defines the runtime entrypoints and hot-reload contract; gameplay generation fills in `src/game/**`.

## Workflow

1. Check `node --version` and `npm --version`.
2. Fresh project: use published scaffold templates if the project provides one, or create the file set below.
3. Existing project: preserve package name and dependency versions unless the user asked for a migration. Preserve the lockfile when it already matches the manifest.
4. Keep the baseline contract:
   - `index.html` contains `canvas#game-canvas` and `div#hud`.
   - `src/main.ts` creates one app/engine wrapper, loads `createScene`, and starts the render loop.
   - An `App`/`Engine`-owning module (e.g. `src/app/App.ts`) owns the engine lifecycle: init, resize, disposal.
   - A single import barrel (e.g. `src/app/engine.ts`) is the project's import surface for engine symbols — keeps import paths consistent as the codebase grows.
   - `src/game/scene.ts` exports `createScene(app)`.
   - `src/game/assets.ts`, `input.ts`, and `state.ts` are small helpers, not mandatory frameworks — create only what's needed.
5. Run the package manager's install if `node_modules/` is missing or the lockfile is stale.
6. Run the type-check script.
7. Run the build script.
8. Start the dev server and keep it running when possible.
9. Verify the browser loads and renders before moving to gameplay work.

If the required browser/GPU stack (Chrome/Chromium + WebGL2) is unavailable, stop and report the missing dependency rather than working around it. Hardware GPU acceleration is preferred; a software renderer (SwiftShader, llvmpipe, lavapipe) still works for iteration but treat it as a misconfiguration to fix before relying on it for final proof, on a host that actually has a GPU.

## Baseline files (Babylon.js example)

```text
index.html
package.json
tsconfig.json
vite.config.ts
src/main.ts
src/style.css
src/app/App.ts
src/app/engine.ts
src/game/scene.ts
src/game/assets.ts
src/game/input.ts
src/game/state.ts
src/assets/models/
src/assets/textures/
src/assets/audio/
src/assets/shaders/
public/
```

Preserve dependency versions on an existing project; on a new project, use current stable releases and record them in `STRUCTURE.md` (don't hardcode specific version numbers into this skill — they go stale).

## Hot-reload contract

Configure the dev server so that editing gameplay/asset code recreates only the `Scene`, not the whole page:

```text
src/game/**     -> scene-change event, recreate Scene only
src/assets/**   -> scene-change event, recreate Scene only
src/app/**      -> full browser reload
public/**       -> full browser reload
index.html      -> full browser reload
vite.config.ts  -> full browser reload
```

The engine and canvas persist across scene reloads. `createScene(app)` must create a fresh scene every call; the app wrapper disposes the previous scene only after the new one is ready (never dispose-then-create — that produces a visible flash and can drop in-flight async loads).

## `STRUCTURE.md`

Write this file in full at scaffold time and keep it current — it is the architecture reference for every later task. Start with this shape:

````markdown
# {Project Name}

## Runtime

- {Engine} {version}
- TypeScript + Vite
- Browser URL: `http://127.0.0.1:5173` (or actual dev port)
- Dimension: {2D/3D}

## App Entry

- `index.html` -> `src/main.ts`
- `src/main.ts` -> creates the app/engine wrapper, loads `createScene(app)`, starts the render loop, handles scene hot reload
- `src/app/App.ts` -> owns engine, active scene, resize, disposal
- `src/app/engine.ts` -> engine import barrel

## Game Entry

- `src/game/scene.ts` -> exports `createScene(app)`
- `src/game/assets.ts` -> imported asset URLs
- `src/game/input.ts` -> optional input helper
- `src/game/state.ts` -> optional state helper

## Planned Modules

- `GameWorld` -> active actors, spawning, high-level rules
- `CameraController` -> camera behavior
- `UIController` -> HUD and menus

## Assets

- Runtime imports: `src/assets/**`
- Stable direct URLs: `public/**`

## Verification

- Type-check command
- Build command
- Dev server
- Screenshot/video capture method (see `verification-and-quirks.md`)
````

Keep `STRUCTURE.md` structural. Do not turn it into a task log — that's `MEMORY.md`'s job.
