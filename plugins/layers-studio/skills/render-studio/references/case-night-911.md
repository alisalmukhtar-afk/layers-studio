# Case study: Night 911 (December 2026)

**Ask:** "A Porsche 911 Turbo S wallpaper that has some live elements, really high quality render... a black Porsche 911 nighttime... Go crazy." Two monitors, a laptop with integrated graphics, Seelen UI widgets on top (notch, dock, desktop tiles).

## What was used

| Piece | Source | Licence | Role |
| --- | --- | --- | --- |
| Porsche 911 (992) Turbo S model with interior | Sketchfab, "Porsche 911 with interior" by n.brizitskaya; fetched as `model.glb` from github.com/JzPii/autonomy (public/models/porsche-911-992) | CC BY 4.0 | The car (meshopt-compressed, 7.3 MB) |
| glTF-Transform 4.5 + meshoptimizer | github.com/donmccurdy/glTF-Transform, github.com/zeux/meshoptimizer | MIT | Decompress and dequantize so Blender can import (16.6 MB out) |
| Blender 5.3, Cycles | blender.org, portable zip | GPL | Scene, materials, lights, render, mask pass, post |
| HDRIs: cobblestone street night (chosen), vignaioli night, modern buildings night, shanghai bund | Poly Haven | CC0 | Light and backdrop, chosen by test renders |
| Researched, not used in code | github.com/codrops/RainEffect, github.com/Anemolo/InfiniteLights, github.com/ASouthernCat/Porsche911-carshow-threejs, github.com/pmndrs/drei | MIT | Ideas for rain, light trails and three.js car staging. A full three.js real-time car was rejected: an offline path-traced frame looks far better and costs a fraction of the GPU |
| esbuild, @seelen-ui/lib | npm | MIT | Bundle the widget with the frames inlined; Seelen wallpaper API |

## How it went

1. Probe: 4.54 m long, 1.31 m tall, nose toward -X; materials located (`body_main`, `red_light_main`, `lights`, `headlights_pattern`, glass, tyres).
2. Look dev, 9 test rounds at 800x500 (t1 to t9), one change each: HDRI choice; lower env and exposure; paint from grey to black; road from hazy to wet with dry patches; milky headlight film off; tail bar red; framing shifted so the car clears the left column of desktop widgets.
3. Finals: front and rear at 2560x1600, 128 samples, about 3 min each on CPU, plus masks.
4. Post in Blender numpy: bloom, vignette, darker foreground, WebP about 150 KB each.
5. Live layer: rain, ground-plane ripples, light sweep on the paint, a passing car's light, lamp signature, neon flicker, grain, breath.
6. Shipped as a Seelen wallpaper widget, front on monitor 1, rear on monitor 2. GPU 8.5% for all of Seelen vs 26.6% before.
7. Feedback: "everything else is amazing"; the reflection of the car in the water was the highlight. The paint sweep and the passing-car wash were "corny" and were removed. The headlights looked cloudy: the model's lens is a grey film at 23% opacity and a glowing film fills the whole lamp; fixed with clear glass and the glow off inside the headlights only, keeping the bumper light bars lit.

## Lessons

- The quality came from real assets and a path tracer, then many small looked-at iterations. No amount of shader work on top would have matched it.
- Check hero details at 1:1 before shipping (headlights were only noticed by the user).
- Motion must have a physical source in the scene. Sweeps and full-frame washes do not.
- Strengthen-or-drop: an effect too subtle to change pixels is cost without benefit; an effect strong enough to notice must be motivated.
- Different panels render darks differently; check on the real screens.

## Files

- Scene, probe, post scripts: `%USERPROFILE%\dev\porsche\scripts` (copies in this skill's `scripts`).
- Widget: `%USERPROFILE%\dev\liquid\src\night` (scene.js shader, main.js Seelen glue, img/).
- Renders: `%USERPROFILE%\dev\porsche\out` (final_front, final_rear, masks, tests).
