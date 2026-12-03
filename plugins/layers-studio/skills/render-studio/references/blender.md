# The Blender recipe

`scripts/render_car_night.py` is the working Night 911 scene script. It is car-specific but every block generalises; copy it and change the materials and camera for a new subject. Run:

```powershell
$b="$HOME\dev\tools\blender-5.3.0-windows-x64\blender.exe"
& $b -b -P render_car_night.py -- glb=car.glb hdri=street_4k.hdr out=t1.png view=front front=-X w=800 h=500 samples=40
```

All parameters are `key=value` after `--`, so look dev is a loop of changing one value and rendering again.

## Anatomy of the scene script

1. **Reset and import.** `read_factory_settings(use_empty=True)`, then `import_scene.gltf`.
2. **Normalise.** Parent everything to an empty, yaw it so the subject faces a known axis (the probe says which way it faces), centre it and put it on z = 0. Print the size as a sanity check.
3. **Materials.** Find the Principled BSDF of each named material and set values directly (a small `setin(node, input, value)` that ignores missing inputs keeps it robust across Blender versions). Unlink texture inputs you replace.
4. **Ground.** A large plane with a procedural material (see below).
5. **World.** HDRI through a Mapping node so `rot=` turns the backdrop and the light together; `env=` sets strength.
6. **Practical lights.** Area lights, invisible to camera, aimed at the subject with a `to_track_quat('-Z','Y')` helper.
7. **Camera.** Position from the subject's length so framing survives a different model; lens, `shift_x`, `shift_y`, depth of field focused at about 0.96 of the distance to the target.
8. **Render settings.** Cycles, adaptive sampling (threshold 0.02), denoise on, glossy bounces 6, transmission bounces 8, caustics off, `blur_glossy` 0.6 (kills fireflies), AgX + Medium High Contrast, 16-bit PNG.
9. **Mask mode** (`mask=1`). Same scene and camera, every material replaced by a flat emission colour (paint red, ground green, lamps blue, rest black), world black, lights hidden, Standard view transform, 24 samples. Depth of field stays on so mask edges match the soft beauty edges.

## Values that worked

| Thing | Setting |
| --- | --- |
| Black car paint | Base (0.006, 0.0065, 0.008), Metallic 0.08, Roughness 0.5, Specular IOR Level 0.22, Coat Weight 1, Coat Roughness 0.015, Coat IOR 1.5. More metallic turns it grey; a lower base roughness makes it plasticky |
| Wet asphalt | Noise (scale 0.22, detail 6) through a ColorRamp (0.44 to 0.53) = puddle mask. Roughness 0.025 in puddles to 0.75 dry; Specular IOR Level 0.9 wet to 0.1 dry (otherwise the dry road reads hazy); base 0.004 to 0.014; a fine noise bump only on the dry parts |
| Lamps | Emission on the lamp materials; tail lamps get their own red copy (strength 4). Headlight lenses: see the lamp lesson in the case study |
| Light rig, night street | Overhead strip 5 x 0.18 m at 3.4 m, 220 W, cool white; magenta neon 6 x 0.2 m at 6.5 m to one side (120 to 300 W); teal neon on the other side (180 W); warm disk lamp behind (1800 W, colour 1.0/0.62/0.3) |
| HDRI strength | 0.6 front, 0.42 rear at night; exposure -0.5 |
| Camera, front three-quarter | (L x 1.02, -L x 0.82, 0.62 m), 34 mm, shift_x -0.13, shift_y 0.05, f/2.2 |
| Camera, rear three-quarter | (-L x 1.12, -L x 0.86, 0.8 m), 36 mm, shift_x 0.08 |
| Test render | 800x500, 40 samples: about 15 s on a 22-thread laptop CPU |
| Final | 2560x1600, 128 samples: about 3 min; mask 1280x800: seconds |

## Problems seen and their fixes

| Looked like | Cause | Fix |
| --- | --- | --- |
| Village backdrop, too bright | Wrong HDRI, strength 0.9 | Night HDRI, strength 0.4 to 0.6, exposure -0.5 |
| Grey, plastic paint | Metallic too high, roughness too low, strong specular | The paint values above |
| Hazy, foggy road | Dry areas still glossy and specular | Specular and roughness both driven by the puddle mask |
| Milky, cloudy headlights | A grey film at 23% opacity plus a glowing film over the whole disc | Lens to clear glass (transmission 1, roughness 0.02, alpha 1) and the glowing film off inside the headlights only (`hl=clear`) |
| Pale tail-light bar | Shared material with the front | Red copy for objects at the tail |
| Subject behind the widgets | Centred framing | Lens shift away from where UI sits |
| Flat grey foreground | Big out-of-focus road area | Darken the bottom third in post |

## Post (`scripts/post.py`)

Blender's numpy, no extra installs. Load the PNG with its colourspace set to **Non-Color** (raw values, no linearising), work on the array, and save a new 8-bit image also tagged Non-Color with `image.save(filepath=..., quality=88)`, so colours round-trip exactly. Steps: bloom = highlights above 0.62 on a quarter-size copy, box-blurred at two radii, added at 0.32; vignette 0.38; bottom 34% darkened up to 42%. Masks are halved and saved as PNG. A 2560x1600 night frame comes out around 150 KB as WebP.

## Other subjects

- **Product or gadget on a background:** studio HDRI at low strength, one large soft key, one rim, a curved backdrop (a bent plane) or `film_transparent = True` for a cut-out PNG or WebP with alpha.
- **Room or landscape:** the HDRI does most of the work; add fog with a Volume Scatter in the world only if the mood needs it (slow on CPU).
- **Loops and turntables:** animate the camera or the HDRI rotation, render frames at 30 fps to PNG, encode with ffmpeg to WebM or MP4 (untested here; ffmpeg is not installed on this PC yet).
- **Speed:** Eevee is much faster than Cycles and fine for stylised or preview work; Cycles for anything that should pass as a photo.
