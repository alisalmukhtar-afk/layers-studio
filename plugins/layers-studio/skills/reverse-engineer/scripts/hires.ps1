# Download key NotchPixel videos at 1080p and pull one frame per second, cropped to the top-centre island area.
$root = Join-Path (Get-Location) "hires"   # run from the research folder
$yt = "$env:USERPROFILE\dev\tools\yt-dlp\yt-dlp.exe"
$ff = "$env:USERPROFILE\dev\tools\node\node_modules\mcp-video-analyzer\node_modules\ffmpeg-static\ffmpeg.exe"
$ids = $args
New-Item -ItemType Directory -Force $root | Out-Null
foreach ($id in $ids) {
  $dir = Join-Path $root $id
  New-Item -ItemType Directory -Force $dir | Out-Null
  $mp4 = Join-Path $dir "v.mp4"
  if (-not (Test-Path $mp4)) {
    & $yt -f "bv*[height<=1080][ext=mp4]/bv*[height<=1080]" --ffmpeg-location (Split-Path $ff) -o $mp4 "https://www.youtube.com/watch?v=$id" | Out-Null
  }
  if (Test-Path $mp4) {
    $fr = Join-Path $dir "f"
    New-Item -ItemType Directory -Force $fr | Out-Null
    & $ff -loglevel error -y -i $mp4 -vf "fps=1,scale=1920:-2" -q:v 3 (Join-Path $fr "%03d.jpg")
    "$id ok " + (Get-ChildItem $fr).Count
  } else { "$id failed" }
}
