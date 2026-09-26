# Verification and Engine/Browser Quirks

## Verification philosophy

The browser path is the runtime. A passing type-check or build is not proof the game works — verify every visible requirement from the browser itself, via screenshot or recorded video. When code and the captured media disagree, trust the media. If a requirement is not visible in a browser capture, treat it as unfinished.

## Working loop

1. Start or reuse the dev server.
2. Implement the next visible/playable slice.
3. Let the dev server hot-reload the scene.
4. Capture an ad hoc screenshot whenever the change is visual (whatever screenshot tooling the project already has — Playwright, a project script, a browser preview tool).
5. Run the type-check.
6. Fix type and runtime console errors before tuning anything visual.
7. Run the build once the slice is clean.
8. Update `STRUCTURE.md` if module ownership, state, or asset contracts changed; update `MEMORY.md` with anything discovered (a quirk, a workaround, something that didn't work).

For long-running or animated work, capture a short frame sequence or a brief video instead of a single still — a static compile-clean page is not proof of a playable game. For a final proof clip, vary the camera or presentation state so it isn't just a static frame; if a requirement is a runtime transition, the capture must actually show the transition, not just the before/after states.

## Browser/GPU validation standard

Required for any browser-based validation to count as real proof:
- A Chromium-based browser is available and controllable (Playwright, Puppeteer, or equivalent).
- WebGL2 is available on the game canvas.
- Hardware GPU acceleration is preferred. A software renderer (SwiftShader, llvmpipe, lavapipe) still completes captures — treat a software-renderer warning as informational on a GPU-less host, but as a misconfiguration to fix on a host that actually has a GPU, before trusting the capture as final proof.
- Console errors/warnings from the dev server are visible somewhere you'll actually read them.

If the browser/GPU stack itself is missing, stop and report the missing dependency — don't improvise a workaround that produces an unverifiable result.

## Stop conditions (all must hold before calling a slice done)

- Type-check passes.
- Build passes.
- Dev server responds and renders.
- Browser validation confirms real (not just attempted) rendering — a screenshot shows the expected scene, not a blank canvas or an error overlay.
- Every visual requirement in the task's Verify criteria is confirmed from a screenshot or video, not inferred from the code.
- `STRUCTURE.md` matches the shipped shape.

## Engine and browser gotchas

- **Import surface discipline** — import engine symbols from the project's own barrel module unless deliberately adding a new export there; keeps import paths consistent as the codebase grows.
- **Explicit loader imports** — model/animation loaders (glTF, etc.) usually need an explicit side-effect import; they don't attach themselves implicitly.
- **Asset import method matters** — use the bundler's URL-import mechanism (e.g. Vite's `?url`) for assets the engine loads by URL at runtime, rather than static `<img>`/fetch-style paths.
- **Runtime vs. static assets** — don't put runtime-loaded source assets in a static/public folder unless they need a stable direct URL; prefer the bundled `src/assets/**` path so the bundler can hash/optimize them.
- **Scene recreation must not leak** — `createScene(app)` (or equivalent) must return a genuinely new scene; the app wrapper should dispose the *previous* scene only after the new one is ready, not before — dispose-then-create causes a visible flash and can drop in-flight async loads.
- **Non-engine listeners aren't auto-disposed** — window/document/pointer-lock/gamepad listeners attached by gameplay code are not cleaned up by the engine's scene-disposal path; own and remove them explicitly in the owning object's `dispose()`.
- **Per-frame observers usually are auto-disposed** — render-loop callbacks registered on the scene itself are typically cleaned up when the scene disposes; this is not the same guarantee as the listener case above.
- **Audio needs a user gesture** — browsers block autoplay before user interaction; design the first meaningful input (a menu click, a "start" tap) to unlock audio, and don't expect audio in a fully automated demo clip with no simulated gesture.
- **Dev-server port hygiene** — if the expected port is already occupied, stop the stale process instead of silently switching ports, unless the user asked for a different port; a silently-different port breaks bookmarked preview URLs and automated capture scripts alike.
- **Console errors are runtime failures** — treat anything the dev server forwards to the terminal from the browser console as a real bug, not noise.
