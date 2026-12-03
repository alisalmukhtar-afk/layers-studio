# Assets and setup

## Install once (no admin prompt)

```powershell
# Blender, portable
$v='5.3.0'; $d="$HOME\dev\tools"; New-Item -ItemType Directory -Force $d | Out-Null
Invoke-WebRequest "https://download.blender.org/release/Blender5.3/blender-$v-windows-x64.zip" -OutFile "$d\blender.zip"
Expand-Archive "$d\blender.zip" $d; Remove-Item "$d\blender.zip"
# glTF-Transform + meshopt decoder, for compressed GLBs (needs Node)
New-Item -ItemType Directory -Force "$d\gltf" | Out-Null; Push-Location "$d\gltf"
npm init -y | Out-Null; npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions @gltf-transform/cli meshoptimizer
Pop-Location
```

Check the release folder name on download.blender.org first; versions move. Avoid `winget install BlenderFoundation.Blender`: it raises a UAC prompt, which must never be approved on the user's behalf.

## Where good assets come from

| Need | Source | Licence | How to fetch |
| --- | --- | --- | --- |
| HDRI light and backdrop | polyhaven.com/hdris (filter: night, urban, studio, sunset) | CC0 | `https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/<slug>_4k.hdr` (2k for tests, 4k for finals) |
| PBR textures (asphalt, concrete, fabric) | polyhaven.com/textures, ambientcg.com | CC0 | Poly Haven: `https://dl.polyhaven.org/file/ph-assets/Textures/...`; ambientCG has direct zip links |
| Simple props and models | polyhaven.com/models | CC0 | glTF downloads on the asset page |
| Cars, gadgets, characters | sketchfab.com, filter "Downloadable" and licence CC BY or CC0 | CC BY needs credit | Sketchfab downloads need a signed-in account. Many CC BY models are also re-hosted in public GitHub repos as `model.glb`; search GitHub for the model name and check the repo credits the author. Night 911's GLB came from `github.com/JzPii/autonomy` (`public/models/porsche-911-992/model.glb`), a re-host of n.brizitskaya's CC BY model |
| Car-show and scene references | github.com/ASouthernCat/Porsche911-carshow-threejs, github.com/pmndrs/drei | MIT | Useful to read for lighting and staging ideas in three.js |
| Rain and light motion ideas | github.com/codrops/RainEffect, github.com/Anemolo/InfiniteLights | MIT | Read for technique; Night 911 wrote its own smaller shader |

Pick HDRIs by rendering the same test shot against three or four candidates (`t2_<name>.png`) and choosing by eye. For Night 911, "cobblestone street night" won over vignaioli night, modern buildings night and shanghai bund: warm lamps and old facades read as a real street without stealing focus.

## Probe before you light

Run `scripts/probe.py` on any new model: it prints the bounding box (real-world size in metres; a car should be about 4.5 m), how many meshes, and the centre of every material, which tells you which way the model faces and which material is the body, glass, lamps, tyres. Then `scripts/matprobe.py` near a part (it lists base colour, metallic, roughness, transmission, alpha, emission and blend mode) when a part looks wrong.

Compressed GLB? If Blender's import fails or the probe shows `EXT_meshopt_compression` or `KHR_mesh_quantization`, run `node decompress.mjs in.glb out.glb`. WebP textures inside the GLB import fine in Blender 4 and later.
