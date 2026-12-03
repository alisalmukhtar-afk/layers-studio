---
name: reverse-engineer
description: Work out exactly how an existing app, widget, site or product looks, moves and behaves, from public evidence and the installed program, so it can be rebuilt better in the user's own style. Store listings and screenshots at full resolution, every promo or demo video downloaded and sampled frame by frame into contact sheets, transcripts and on-screen text, measured sizes, colours, type and animation timing, and a teardown of the installed app or platform (package files, bundled widgets, command enums, logs, settings, window probing, UI Automation, app.asar, .NET decompiling, file, registry and network tracing). Use it when the user says "reverse engineer", "copy how X does it", "make it like X but better", "beat X", "how does X work", or points at a paid app, store page, YouTube channel or installed program to learn from. Pairs with the layers skill (this gathers the evidence; layers builds the better version).
---

# Reverse engineer

The aim is a **better version in the user's own world**, built from evidence rather than guesses. Gather everything, measure it, write a brief, then hand it to the layers skill. Learn how it works; never copy its code, art, sound, name or branding (see "Keep it clean").

The NotchPixel teardown (76 YouTube videos, 10 Store screenshots at 4K, the full Store text and reviews) that produced the Liquid Notch is the worked example: `%USERPROFILE%\dev\research\notchpixel` (`BRIEF.md` is the brief it ended in). The Seelen platform teardown that made the widgets possible is in the seelen-widgets skill.

## Tools on this PC (portable, no installer)

| Tool | Path |
| --- | --- |
| yt-dlp | `%USERPROFILE%\dev\tools\yt-dlp\yt-dlp.exe` |
| ffmpeg | `%USERPROFILE%\dev\tools\node\node_modules\mcp-video-analyzer\node_modules\ffmpeg-static\ffmpeg.exe` |
| mcp-video-analyzer CLI (frames, transcript with Whisper fallback, OCR, metadata) | `node %USERPROFILE%\dev\tools\node\node_modules\mcp-video-analyzer\dist\index.js analyze <url> --detail detailed --max-frames 12 --out <dir>` |
| sharp (crops, contact sheets) | required from the mcp-video-analyzer folder, as the scripts do |
| Node, Python 3.13, uv, git, Blender | `%USERPROFILE%\dev\tools\{node,python313,uv,git,blender-5.3.0-windows-x64}` |

On another PC, get the same as portable zips first (no admin prompts).

## Workflow

1. **List every source.** Store page, official site, docs, changelog, the YouTube channel (all uploads, newest and oldest), reviews, Reddit threads, the installed app. Write the list down; "watched every video" is a claim you must be able to back.
2. **Pull the stills at full size.** For a Microsoft Store app, the storefront API returns the full text, rating and the original screenshot URLs (they come back at native size, 3840x2160 for NotchPixel). Details in [references/evidence.md](references/evidence.md).
3. **Video, wide then deep.**
   - Wide: `scripts/run.mjs <ids...>` analyses every video (three at a time, cached), keeps 12 key frames, the transcript and OCR, and builds a contact sheet per video. `scripts/digest.mjs` turns all of it into one `digest.md` sorted by date (title, views, what is said, on-screen text). Read the digest and every sheet.
   - Deep: for the videos that show the parts you are rebuilding, `scripts/hires.ps1 <ids...>` downloads 1080p and pulls one frame a second. `scripts/sheet2.mjs <framesDir> <out.jpg> <from> <to> [step] [crop...]` makes a stamped grid of a time range, cropped to the area that matters. `scripts/crop.mjs` cuts one region out at full size for measuring.
   - For animation: re-extract a short range at the source frame rate (`-vf fps=60` or `fps=30`) and step through it frame by frame (see the reference).
4. **Measure, don't eyeball.** From full-size frames and crops: sizes in pixels against a known reference (screen width, taskbar height, a 16 px icon), corner radii, spacing, font family and weights, colours sampled from flat areas (not anti-aliased edges), shadow and blur radius, timing in frames. Write numbers into the brief.
5. **Tear down the installed thing** when there is one: what it is built with, its files, settings, logs, windows and messages. Techniques by stack in [references/teardown.md](references/teardown.md). Read only; back up before changing any setting you poke.
6. **Write the brief** (template below) and take it into the layers skill: the keep list is the user's world, not the original's.
7. **Verify against the evidence** once built: put your screenshot next to the matching frame and compare size, motion and states.

## The brief

```markdown
# <Ours> vs <Theirs>: brief
## Outcome            one paragraph in the user's words
## Context            screens, input, what runs next to it
## What it is         every feature, state and pop-up, with measured sizes and timings; cite video ids and seconds
## Where it is weak   numbered openings (generic look, tiny targets, no labels, tours, idle cost...)
## Keep list          the user's own world that must carry forward
## Fix list           what ours lacks today
## Ask list           ticked as you go
```

## Rules

- **Cite everything.** Every claim in the brief points at a frame (`8pI-BY8ODH0 @ 42s`), a screenshot or a file. Unsourced claims are guesses; mark them.
- **Whole set, then the best parts.** Skim all of it once before going deep on anything, or you will rebuild the wrong version (channels drift; the oldest videos often show removed features).
- **Whisper on music-only videos invents lyrics.** `digest.mjs` drops those; trust OCR and the frames there.
- **Clicks only where you are allowed.** Probing your own installed copy is fine. Never bypass a licence, paywall, DRM or sign-in, and never pull private data from someone else's service.
- **Keep it clean.** Personal use and learning only. Rebuild the ideas in the user's own style; do not redistribute their code, assets, icons, sounds or name, and keep anything copied out of a package (fonts, icons) in a local research folder, never in the shipped build.

## Going further (ideas not yet used here)

Frame-accurate curve fitting of animations, UI Automation trees of the live app, unpacking Electron `app.asar`, ILSpy for .NET, Resource Hacker for icons and fonts, Process Monitor for file and registry access, Fiddler or mitmproxy for its network calls, Spy++ or WinSpy for window classes and styles. How to run each one is in [references/teardown.md](references/teardown.md).

## Related skills

layers (builds the better version from the brief), seelen-widgets (the platform teardown already done), render-studio (when the original's look is a real render).
