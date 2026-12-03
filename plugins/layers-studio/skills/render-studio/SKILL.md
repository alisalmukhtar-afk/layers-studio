---
name: render-studio
description: Make photoreal, high-end graphics by rendering real 3D scenes offline (Blender Cycles, headless, free CC0 and CC BY assets) and, when it should move, bringing the frames to life with a small masked WebGL2 layer. Use it whenever a picture has to look real or premium rather than drawn - a live or still wallpaper, a hero image or background for an artifact, site or app, a product or object shot, a car, gadget, room or landscape, a dark moody scene behind UI, an app-store style mockup, a realistic icon or object on a transparent background, a turntable or short loop - or when someone says "realistic", "render", "high quality", "like a photo", "cinematic", "go crazy" about a visual. Works alongside the layers skill (layers decides what to build; this makes the graphics). Not for flat illustration, icons, charts or diagrams, which stay SVG or canvas.
---

# Render Studio

Real light beats drawn light. When a graphic should look like a photograph, build the scene in 3D with real assets, render it with a path tracer, finish it like a photographer would, and only then add motion, sparingly. This skill is the pipeline that made "Night 911" (a black 911 Turbo S on a wet street at night, live on two monitors); the case study is in [references/case-night-911.md](references/case-night-911.md).

## Where it runs (pick the best tier available)

1. **Claude Code on a PC (best):** the full pipeline below. Blender renders the real scene; the result ships as a still, a live wallpaper, or artifact assets (upload the WebP with the Artifact tool's `asset: true`).
2. **Chat with code execution:** try `pip install bpy` (Blender as a Python module) in the sandbox and run the same scene script headless with Cycles on CPU at modest sizes (1280x800, 64 samples). Asset downloads may be blocked there: build the scene from primitives, procedural materials and Blender's own sky (Nishita) or a studio rig instead of a downloaded HDRI. Hand the PNG or WebP to the artifact.
3. **Chat without Blender (still pristine, real time):** a three.js scene in the artifact: `MeshPhysicalMaterial` (clearcoat, sheen, transmission, IOR), image-based light from `RoomEnvironment` through `PMREMGenerator`, `ACESFilmicToneMapping` or AgX, soft shadows, one key light with a reason to exist, a reflective floor, `devicePixelRatio` up to 2, and the same rules below (real light, restrained motion, no sweeps or glows). Model geometry procedurally or from a CC0 glTF the user supplies.

Say which tier you used. If tier 1 is possible later, offer to re-render the hero there.

## The pipeline at a glance

| Step | What | Time on a laptop CPU |
| --- | --- | --- |
| 1. Brief | Subject, mood, where it will be seen, what must stay clear for UI or text | minutes |
| 2. Assets | A model (CC BY or CC0), an HDRI for light and backdrop, maybe textures | 5 to 15 min |
| 3. Probe | Size, which way it faces, what each material is and where it sits | 1 min |
| 4. Look dev | Low-res test renders, one change at a time, judged by eye | 15 s each |
| 5. Finals | Full resolution beauty pass plus a flat mask pass | 3 min each at 2560x1600, 128 samples |
| 6. Post | Bloom on highlights, vignette, sink dull areas, export WebP | 30 s |
| 7. Live layer (optional) | One shader that uses the masks to add physically motivated motion | an hour |
| 8. Ship and measure | Put it where it lives, check it there, measure GPU and memory | minutes |

## Tools (all free; no installer prompts)

- **Blender** (portable zip from blender.org, not winget: the installer raises an admin prompt). On the author's PC: `%USERPROFILE%\dev\tools\blender-5.3.0-windows-x64\blender.exe`. Run headless: `blender -b -P script.py -- key=value ...`. Cycles on CPU is fine; it tries GPU backends first.
- **glTF-Transform** (github.com/donmccurdy/glTF-Transform) with **meshoptimizer** (github.com/zeux/meshoptimizer): Blender cannot import meshopt-compressed or quantized GLBs. `scripts/decompress.mjs` unpacks them. On the author's PC: `%USERPROFILE%\dev\tools\gltf` (`node decompress.mjs in.glb out.glb`).
- **numpy inside Blender's Python** for post-processing, so nothing else needs installing.
- **esbuild** to bundle a live layer with its images inlined as data URLs.

Setup commands and asset sources: [references/assets.md](references/assets.md).

## Rules that make it look expensive

1. **Light from a real place.** Light the scene with an HDRI that matches the mood (night street, studio, overcast), then add two or three small practical lights with a reason to exist: a strip overhead that draws the roofline, a coloured neon out of frame, a warm lamp behind for a rim. Every light should be explainable.
2. **Materials decide realism.** Black paint is almost no base colour, low metallic, mid roughness, under a near-mirror clear coat. Wet ground is two materials blended by a noise mask: near-mirror puddles and rough dry patches, with specular following the mask. Fix model materials that cheat (see the lamp lesson in the case study).
3. **A camera like a photographer's.** 34 to 38 mm for a three-quarter car shot, eye or knee height, shallow depth of field (f/2 to f/2.8), and lens shift (not rotation) to move the subject and keep verticals straight.
4. **Leave room for the UI.** Before final renders, know where text, widgets or a dock will sit and frame the subject away from them with `shift_x` and `shift_y`. A great render behind clutter looks worse than a good one with space.
5. **Filmic colour.** AgX with the Medium High Contrast look, exposure around -0.5 for night. Render 16-bit PNG; compress only at the end.
6. **Iterate by looking.** Render at 800x500 with about 40 samples, open the image, name the single worst thing, change one parameter, render again. Keep each test as t1, t2... so you can compare. Expect 8 to 12 rounds.
7. **Finish in post, gently.** Bloom only on highlights, a vignette, and darken flat foreground. Never a global glow.

The full recipe (scene script anatomy, material values, light rig, cameras, masks, post) is in [references/blender.md](references/blender.md).

## When it should move

Motion comes last and must be motivated by the scene. Render a **mask pass** with the beauty pass (flat colours: R paint, G ground, B lamps) and drive everything from it. What worked, what did not, the shader, pacing and how to verify subtle effects are in [references/live-layer.md](references/live-layer.md).

- **Keep:** rain streaks lit by what is behind them; ripples laid on the ground plane and visible only where puddles reflect light; a light signature running along the lamps now and then; a neon that fails for a moment; film grain; a very slow zoom breath.
- **Never:** synthetic light sweeps across the subject, or any light wash crossing the whole frame. The user called these corny and they were removed. If an effect has no physical source in the scene, it reads as a screensaver.

## Using renders outside wallpapers

Artifacts, sites, app screens, product pages, decks, icons: see [references/use-in-ui.md](references/use-in-ui.md). In short: render at the size it will be shown times the pixel ratio, export WebP (about q85), give the subject negative space where the text goes, render a transparent background (`film_transparent`) for objects that sit on UI, and credit CC BY authors where the work is published.

## Licences and honesty

- CC0 (Poly Haven HDRIs, textures and models) needs nothing. CC BY (many Sketchfab models) needs a visible credit wherever the work is shared: author, title, link, licence.
- Real products carry trademarks. A personal wallpaper is fine; in published work, never present a render as the brand's own material, and do not use logos to imply endorsement.
- Say what was verified (seen on the real screen, measured) and what was only seen in a preview.

## Verify before calling it done

- Look at every final at full size and at a 1:1 crop of the hero detail (headlights, eyes, logos, edges).
- For anything live: preview with a frozen clock (`?t=12&freeze=1`) to inspect exact moments, read pixels back to prove a subtle effect is actually there, then watch it live where it will be used.
- Measure cost where it runs: GPU engine utilisation per process and memory per process, before and after (commands in live-layer.md). Night 911 at 24 fps used 8.5% of an integrated GPU for all Seelen widgets together, down from 26.6% with the previous procedural wallpaper.

## Related skills

layers (what to build around the picture), seelen-widgets (running a live wallpaper on the Windows desktop), windows-perf-audit (measuring its cost), machine-handoff (redoing a render on another PC), reverse-engineer (matching a reference look from videos and screenshots).
