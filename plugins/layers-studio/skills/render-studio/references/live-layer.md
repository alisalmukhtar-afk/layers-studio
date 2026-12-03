# The live layer

A rendered frame plus a mask, composited every frame by one fragment shader. The frame does the realism; the shader only adds what a camera would see move. Template: `scripts/live/scene.js` (WebGL2, no dependencies) and `scripts/live/preview.html`.

## Inputs

- **Beauty frame:** WebP from the post step.
- **Mask:** flat colours from the same camera. R = the subject's paint or skin, G = ground or water, B = lamps and emissive parts. Half resolution is plenty.
- **Horizon:** found automatically from the mask (the highest row where the ground colour starts at either edge). Ripples use it to lay rings on the ground plane.

## Effects that earned their place

| Effect | How | Why it reads as real |
| --- | --- | --- |
| Rain | Three layers of slanted streaks in tall hashed cells, different scales and speeds; brightness = a little plus the local light (a mip-5 sample of the frame) | Streaks only show where something lights them, like real rain at night |
| Ripples | Rings in cells laid on the ground plane: depth z = 1/(y - horizon), cell coords (x z 5.5, z 8) so rings are flat ellipses, bigger near the camera; few cells active (hash > 0.88); each ring grows and fades on its own beat; shown only where the puddle already reflects light; a tiny vertical warp of the reflection | Perspective-correct, sparse, and gated by reflections. The first version (a uniform grid of rings) looked like a pattern, not rain |
| Lamp signature | Every 2.5 to 4 min a bright pass runs along the B mask, plus a faint slow breath | A real car's light signature; motivated |
| Neon flicker | Magenta-ish pixels (r + b high, g low) dim for 0.2 to 0.8 s every 18 to 58 s | Failing neon is a familiar city detail |
| Grain | Hash noise, 2% | Hides banding and makes it read as a photo |
| Breath | Zoom 1.0 to 1.024 over 56 s about a focus point on the subject | Barely noticed, keeps it alive |

## Effects that were rejected

- **Light sweep over the paint** (a bright diagonal band travelling along the body) and **a passing car's light washing across the whole frame**. The user called both corny. Lesson: if nobody in the scene could cast that light, do not add it. No global overlays, no sweeps, no lens flares that move.

## Pacing and cost

- One canvas, one draw per monitor view (`gl.viewport` per view), `powerPreference: 'low-power'`, no antialias, no preserveDrawingBuffer.
- 24 fps on mains, 15 on battery; skip frames for any monitor covered by a maximised or fullscreen window; nothing at all while the page is hidden.
- Each view runs its own event timetable so two monitors never move in lockstep.
- Measured on an integrated GPU (two monitors, both frames 2560x1600): 8.5% of 3D engine for the whole Seelen process tree, versus 26.6% with the previous procedural wallpaper; CPU negligible. Memory: about 40 MB for the page plus about 80 MB of textures (two frames with mipmaps and two masks) in the shared GPU process.

## Verifying subtle motion

- **Freeze time:** the preview takes `?f=0|1`, `?split=1`, `?t=<seconds>` and `&freeze=1`, so you can screenshot one exact moment of an event.
- **Prove it is there:** render two moments and read pixels back in the same task (`gl.readPixels` right after `render()`), diff a row. Effects that change pixels by less than about 10/765 are invisible; either strengthen them or drop them. Remember the event scheduler mutates its state: rendering a later time reschedules the earlier event.
- **Look where it lives:** the real desktop or page, not only the preview. Different panels show darks differently.

## Measuring cost on Windows

```powershell
# GPU 3D engine share per process, averaged over 8 s
(Get-Counter '\GPU Engine(*engtype_3D)\Utilization Percentage' -SampleInterval 2 -MaxSamples 4).CounterSamples |
  Group-Object { ($_.InstanceName -split '_')[1] } |
  % { [pscustomobject]@{ proc=(Get-Process -Id ([int]$_.Name) -EA 0).ProcessName; pct=[math]::Round(($_.Group | Measure CookedValue -Sum).Sum/4,1) } } |
  ? pct -gt 0.5 | Sort pct -Desc
# memory per WebView2 host app
Get-CimInstance Win32_Process -Filter "Name='msedgewebview2.exe'" | Group-Object { if ($_.CommandLine -match '--webview-exe-name=(\S+)') { $matches[1] } } |
  % { '{0} {1:N0} MB private' -f $_.Name, (($_.Group | % { (Get-Process -Id $_.ProcessId -EA 0).PrivateMemorySize64 } | Measure -Sum).Sum/1MB) }
```

## Shipping a live layer

- **Seelen widget:** Desktop preset, `instances: Single`, call `SetAsWallpaper`, hold the zoom at 1/devicePixelRatio, images inlined by esbuild (`loader: {'.webp':'dataurl','.png':'dataurl'}`). See the night-911 source in `%USERPROFILE%\dev\liquid\src\night`.
- **Web page or artifact:** the same `scene.js` on a full-bleed canvas behind the content; pause on `visibilitychange` and when scrolled out of view (IntersectionObserver); honour `prefers-reduced-motion` by drawing one still frame.
