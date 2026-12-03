# Gathering public evidence

## Microsoft Store apps

The product id is the 12 character code in the Store URL (`apps.microsoft.com/detail/9MXCRL0XBGPH` is NotchPixel).

```powershell
$h = @{ 'User-Agent' = 'Mozilla/5.0' }
# find an id by name
Invoke-RestMethod 'https://storeedgefd.dsx.mp.microsoft.com/v9.0/search?query=NotchPixel&market=US&locale=en-US&deviceFamily=windows.desktop' -Headers $h
# full product: description, features, rating, size, screenshots
$p = Invoke-RestMethod 'https://storeedgefd.dsx.mp.microsoft.com/v9.0/products/9MXCRL0XBGPH?market=US&locale=en-US&deviceFamily=Windows.Desktop' -Headers $h
$p | ConvertTo-Json -Depth 12 | Out-File product.json -Encoding utf8
```

Search `product.json` for `store-images.s-microsoft.com/image/apps.` to get the screenshot URLs. Downloaded as is, they are the originals (NotchPixel's were 3840x2160 PNG). Save them as `store4k\01.png` and so on, and make 1500 px previews with `crop.mjs` for reading. The page text and reviews are on the web listing too (read it with the browser pane's `get_page_text`).

## YouTube

- **All uploads of a channel:** `yt-dlp --flat-playlist --print "%(id)s %(upload_date)s %(duration)s %(title)s" https://www.youtube.com/@<channel>/videos` (also `/shorts`).
- **Wide pass:** `node scripts/run.mjs <id> <id> ...` run from the research folder (or set `$env:RE_ROOT`); the same for `digest.mjs` and `hires.ps1`. Each video gets `result.json` (metadata, transcript, OCR, frame list), `frames\`, `sheet.jpg`. Then `node scripts/digest.mjs` writes `digest.md`.
- **Deep pass:** `powershell -File scripts/hires.ps1 <id> ...` gives `hires\<id>\v.mp4` and `f\001.jpg...` at one frame a second, 1920 wide.
- **A stamped grid of seconds 40 to 64, cropped to the top centre:** `node scripts/sheet2.mjs hires\<id>\f out.jpg 40 64 2 640 0 640 220 760 2`.
- **One region full size:** `node scripts/crop.mjs in.jpg out.png <left> <top> <w> <h> [resizeWidth]`.

## Animation timing

```powershell
& $ff -ss 41.5 -t 1.5 -i v.mp4 -vf "fps=60,crop=640:220:640:0" anim\%03d.png
```

Step through the frames: note the frame where motion starts and where it settles. Duration = frames / 60. For the curve, track one edge (the island's width, say) per frame and compare with candidate easings: a spring shows overshoot then settle; ease out decelerates without overshoot. Write it as `width 180 to 360 px, 22 frames (0.37 s), one overshoot of 6 px` rather than "bouncy".

## Measuring

- Use full-size frames, never contact sheets.
- Scale: find something of known size in the same frame (screen width, a 16 or 24 px icon, the Windows taskbar at 48 px for 100% scale) and convert.
- Colours: sample the middle of a flat area. Video compression shifts colour; prefer the Store PNGs for exact values.
- Type: compare letter shapes (a, g, R, 1) against Segoe UI Variable, Inter, SF Pro and the like; note weight and size per role.
