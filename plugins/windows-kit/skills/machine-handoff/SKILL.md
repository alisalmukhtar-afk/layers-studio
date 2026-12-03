---
name: machine-handoff
description: Package a whole setup built on one PC (widgets, apps, wallpapers, settings, saved data and layouts, scripts, skills) so Claude Code on another PC can rebuild it exactly, and move it there. Exports state with user paths rewritten, writes an installer that backs up first and edits settings safely, writes a START-HERE brief for the other Claude (preferences, ordered parts, a verify checklist, reference images for the look), test-runs every script, zips it, and transfers it through OneDrive with a hash check. Use it when the user says "handoff", "set this up on my desktop", "do the same on my other PC", "make it exact on the other computer", "my other Claude should do it", or asks whether the other PC's Claude can see this chat. Also when a setup should survive a reinstall.
---

# Machine handoff

The other PC's Claude starts with nothing: it cannot see this chat, this session's memory, or Remote Control (Remote Control lets the user drive **this** session from another device; it does not share it with another machine's Claude). Everything it needs goes in one folder that it can read cold. The worked example is `%USERPROFILE%\dev\liquid-handoff` (Liquid Notch, Dock, Desk and Night 911 on Seelen).

## The folder

```
<name>-handoff/
  START-HERE.md        the brief for the other Claude: read first
  HANDOFF.md           how everything works and looks (design notes, ids, files)
  install.ps1          one command that installs, restores state and enables
  widgets/ or app/     built output, ready to copy
  state/               the user's saved data and layouts, exported from this PC
  source/              full source, build script, previews, and scripts for any step done there
  assets/              large inputs (models, HDRIs) or a script that downloads them
  reference/           pictures of the finished look to match
  skills/              every skill used, so the other Claude works the same way
```

## Steps

1. **Inventory** what makes the setup: code, built output, settings blocks, data files, layouts, pins, fonts, scheduled helpers, and which built-in things were switched off. Ask "what would be missing if only the code moved?"
2. **Export state.** Copy data files (for Seelen: `data\<publisher>-<name>\`, `seelen-weg\state.yml`). Store layouts **by monitor position** (primary first, then left to right), not by monitor id, which differs on every PC. Replace absolute user paths (`%USERPROFILE%`) with a marker and swap in `$env:USERPROFILE` on install. Never copy tokens, passwords, cookies or browser profiles.
3. **Write `install.ps1`:**
   - back up everything it touches into a dated folder on the Desktop first;
   - copy files with absolute paths and no BOM where the target app cares (`[IO.File]::WriteAllText(p, t, (New-Object Text.UTF8Encoding $false))`);
   - edit settings as text with a targeted regex, then validate with `ConvertFrom-Json` before writing; insert a block when the key is missing;
   - switches for the choices the user might want (`-Wallpaper white|black|none`, `-NoState`, `-Keep...`);
   - restart the host app at the end and print what it did;
   - no admin rights, no UAC prompts; parse-check it (`[System.Management.Automation.Language.Parser]::ParseFile`) and dry-run what you can on this PC.
4. **Steps the other PC must do itself** (a render, a build with its GPU): give them a script with a `-Test` mode, run that test here, and put the expected result in `reference/`.
5. **Write START-HERE.md** with the template below. Be exact: names, sizes, positions, colours, ids, what must not appear (things the user rejected).
6. **Copy the skills** used (`%USERPROFILE%\.claude\skills\<name>`), all of them, and tell the other Claude to install them, backing up any same-named folder first.
7. **Zip and transfer** (below), then tell the user the one sentence to type on the other PC.
8. **Update memory** on this PC with where the handoff lives and its parameters.

## START-HERE template

```markdown
# Start here (for Claude Code on <the other PC>)
What you are setting up, in two lines, and the one difference from this PC if any.
## How the user likes to work      preferences and hard rules (no em dashes, never approve UAC, back up first...)
## What is in this folder          table of paths
## A. Prerequisites                apps, skills to install, portable tools with exact URLs
## B. Build or render here         commands, test mode first, what the result must look like (with reference images)
## C. Install                      the one command, and what the user must click themselves
## D. Verify on the real screens   a checklist, one line per visible behaviour
## E. Report                       what to tell the user, and what to keep
## Credits                         licences of any third-party assets
```

## Transfer

OneDrive is the simplest path between the user's PCs.

```powershell
if (-not (Get-Process OneDrive -ErrorAction SilentlyContinue)) { Start-Process "$env:LOCALAPPDATA\Microsoft\OneDrive\OneDrive.exe" '/background' }
Compress-Archive <folder> <folder>.zip -Force
$dst = "$env:OneDrive\<Name> handoff"; New-Item -ItemType Directory -Force $dst | Out-Null
Copy-Item <folder>.zip $dst -Force
(Get-FileHash <folder>.zip).Hash -eq (Get-FileHash "$dst\<folder>.zip").Hash
```

Add a short `READ ME FIRST.txt` beside the zip with the sentence to give the other Claude. Upload is done when the file's attributes show `ReparsePoint` (OneDrive manages it) and the OneDrive icon shows it synced; give it a minute for large zips. If OneDrive is not signed in, the user signs in (never you). Alternatives: a USB stick, or a private GitHub repo for code only (never for state with personal data).

**What the user types on the other PC:** "Unzip `OneDrive\<Name> handoff\<folder>.zip` to `%USERPROFILE%\dev`, then read `START-HERE.md` in it and do everything it says."

## Related skills

seelen-widgets (what the Liquid installer touches), render-studio (renders the other PC redoes), layers (the user's process, shipped in `skills/`), windows-perf-audit (the cost check in part D).
