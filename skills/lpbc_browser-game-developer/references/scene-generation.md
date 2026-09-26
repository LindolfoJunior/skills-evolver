# Scene Generation

`src/game/scene.ts` is the main game implementation entry. It must export:

```ts
export async function createScene(app: App): Promise<Scene>
```

`createScene` should create a fresh scene every time — hot reload calls it repeatedly while the engine and canvas stay alive.

## Ownership pattern

Small games can keep scene setup and a few classes in `src/game/scene.ts`. Move code out when ownership becomes clearer:

```text
src/game/world/GameWorld.ts
src/game/actors/Player.ts
src/game/actors/Enemy.ts
src/game/camera/CameraController.ts
src/game/ui/UIController.ts
```

Gameplay objects may own engine meshes/sprites, materials, animations, input state, and cleanup. Keep object-specific behavior with the object. Keep broad world rules in `GameWorld` or equivalent.

## Update loop

Prefer one high-level scene update hook that delegates to owned objects:

```ts
scene.onBeforeRenderObservable.add(() => {
  const delta = scene.getEngine().getDeltaTime() / 1000;
  world.update(delta);
});
```

(Substitute the equivalent per-frame hook for the engine in use — Three.js's render-loop callback, Pixi's `app.ticker`, etc.)

Dispose scene-owned observers, meshes, materials, textures, and sounds through the engine's own scene-disposal path whenever possible. If a gameplay object attaches DOM/window listeners (resize, keyboard, pointer-lock, gamepad), give it an explicit `dispose()` — these are not cleaned up automatically by scene disposal.

## Camera

Use the engine's camera types directly rather than a custom abstraction. An orbit/arc-rotate camera is a good default for inspection and generated scenes; use a first-person or custom camera controller for character-driven games.

Attach controls to the canvas only for interactive camera modes. Automated presentation paths (for recorded proof clips) should use deterministic camera motion rather than live pointer input.

## Input

Use an `InputState` or a game-specific `InputManager` to expose semantic actions (`moveForward`, `jump`, `interact`). Do not spread raw key checks through unrelated classes.

## UI

Use DOM HUD (`#hud`) for text overlays, menus, and conventional browser UI. Use engine-native GUI or mesh/sprite text only when UI must live inside the 3D/2D world itself.

## Asset loading

Keep asset URL imports in `src/game/assets.ts`:

```ts
import heroUrl from "../assets/models/hero.glb?url";

export const assets = {
  hero: heroUrl,
} as const;
```

Import loader extensions explicitly (e.g. a GLTF loader module) rather than relying on them being pulled in implicitly.

## Presentation mode

For a final proof video, add deterministic presentation behavior when needed:

- scripted camera orbit or path
- autoplaying interaction sequence
- seeded spawn pattern
- visible state transitions

Do not depend on manual input to prove the final behavior — an automated pass must demonstrate it on its own.
