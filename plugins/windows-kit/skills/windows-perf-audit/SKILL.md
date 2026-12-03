---
name: windows-perf-audit
description: Measure what is really using a Windows PC's RAM, CPU and GPU, explain it in plain words, and safely make idle use lighter. Attributes WebView2 and Edge helper processes to the app that hosts them (Seelen, Claude, Teams, widgets), separates private memory from working set and cache, measures GPU 3D engine use per app, spots WebView2 falling back to software rendering, and cleans up with backups, before and after numbers and no admin shortcuts. Use it when the user asks "is it heavy", "how's my usage", "why is RAM at 80%", "the PC feels slow", "will this widget or wallpaper slow my games", "clear up some apps", "lower my idle RAM", or after building anything that runs all the time (widgets, live wallpapers, background helpers).
---

# Windows performance audit

Numbers first, then plain words, then only the cleanup the user agrees to. Example numbers come from the author's laptop (16 GB RAM, integrated GPU, Seelen UI widgets and a live wallpaper).

## 1. Measure

```powershell
powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\.claude\skills\windows-perf-audit\scripts\audit.ps1" -Seconds 5
```

Read only. It prints RAM in use with commit and standby, **private memory by app** with WebView2 children counted under their host (`--webview-exe-name`), GPU 3D engine use by app, CPU by app over the window, and whether each WebView2 GPU process is on hardware (`--use-angle=d3d11`) or **software** (`--use-gl=disabled`).

Take it twice: at idle (nothing open but the always-on things) and in the situation the user cares about (a game, a fullscreen video). For a widget or wallpaper, also measure with a window maximised over it: a good one drops to near zero GPU.

## 2. Explain (what the numbers mean)

- **RAM percent alone is not a problem.** Windows keeps recently used files in standby and uses memory that would otherwise sit empty. 70 to 80% in use on 16 GB at idle with browsers and Electron apps open is normal. Trouble looks like: commit near the commit limit, hard faults climbing while things stutter, or free plus standby under about 1 GB.
- **Private memory is what an app really owns;** working set is what is in RAM right now and can be trimmed. Rank by private.
- **Electron and WebView2 apps are each a small browser:** Claude, ChatGPT, Teams, Discord, Seelen's widgets. Every Seelen widget window is its own renderer (about 60 to 120 MB each); 11 renderers came to about 1 GB private.
- **GPU percent is of the whole GPU,** and the compositor (`dwm.exe`) always takes some. On this laptop Seelen with the live wallpaper used about 7 to 8% of the integrated GPU at 24 fps, paused under maximised windows.
- **Games** are limited by the GPU and CPU while they run; the wallpaper pauses under a fullscreen or maximised window, and the notch hides in fullscreen.

Say the answer in two or three lines with the top three consumers and what each costs, then offer cleanup.

## 3. Clean up (only what the user agrees to)

Least destructive first, and say what each step frees:

1. **Close what they don't need open** (they choose). Windowless background browsers: Edge's "Startup boost" and "Continue running background apps" keep `msedge.exe` alive with no window; turning those off is in Edge's own settings (the user's call, it is an app setting).
2. **Trim always-on things you built:** merge or disable redundant widgets (each is a renderer), lower a live wallpaper's frame rate, pause on battery, stop timers while hidden. That is code you own: change it, redeploy, measure again.
3. **Startup apps:** list them (`Get-CimInstance Win32_StartupCommand`, Task Manager's Startup tab) and let the user pick; disable through Task Manager, never by deleting registry keys.
4. **Uninstall unwanted software** (AdBlock360 was one): use its own uninstaller or `msiexec /x {ProductCode}`. It raises a UAC prompt; **the user approves it, never you**. Then check for leftovers: processes, services (`Get-Service *name*`), drivers (`driverquery`, `pnputil /enum-drivers`), scheduled tasks, Run keys, and folders in Program Files, `%APPDATA%`, `%LOCALAPPDATA%`. A leftover Program Files folder needs admin to delete: give the user the one command to run themselves.
5. **Don't** turn off Defender, Smart App Control, Windows Update, the page file or services you don't understand, and don't install "RAM cleaner" or "optimizer" tools. They don't make a PC faster.

## 4. Before and after

Run `audit.ps1` again and report the change in the same units (GB in use, MB private for the app, GPU %). Name what you couldn't change and why.

## Software rendering (WebView2)

If a widget or app suddenly runs at about 10 fps or its GPU process shows `SOFTWARE`, WebView2 fell back after a display or driver change. Restart the host app (for Seelen, `slu.exe restart`; see the seelen-widgets skill). Don't redesign the animation first.

## Related skills

seelen-widgets (the widgets measured here), render-studio (live wallpaper costs and pacing), layers (anything that runs all the time is checked with this before it ships).
