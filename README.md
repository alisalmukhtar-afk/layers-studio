# Layers Studio

Five Claude skills that make Claude build things properly and make graphics look real. Add this repo once and you get every improvement automatically.

| Skill | What it does | Works in |
| --- | --- | --- |
| **layers** | A process for building apps, artifacts, tools, games and sites people love: it sizes the work by itself (full build, feature or fix) and runs think, deepen, design, plan, build, test and ship. Anything people see gets designed. | Chat, Cowork, Claude Code |
| **render-studio** | Photoreal graphics: renders real 3D scenes (Blender Cycles, free CC0 and CC BY models and lighting), finishes them like a photographer, and adds subtle live motion with a small WebGL layer. For hero images, backgrounds, product shots, wallpapers and realistic objects in artifacts. | Best in Claude Code; chat falls back to a real-time 3D scene |
| **reverse-engineer** | Studies an existing app from its store page, every promo video (frame by frame) and the installed program, measures it, and writes a brief for building a better version. | Claude Code (chat can do the reading and the brief) |
| **windows-perf-audit** | Measures what really uses a Windows PC's RAM, CPU and GPU, explains it plainly, and cleans up safely. Includes `audit.ps1`. | Claude Code on Windows |
| **machine-handoff** | Packages a whole setup so Claude on another PC can rebuild it exactly, and moves it there. | Claude Code |

They point at each other: layers calls render-studio when a picture should look real, reverse-engineer when you want to beat an app, and the audit before anything that runs all the time ships.

## Install once (Claude chat, desktop, Cowork)

On a paid plan:

1. Open **Customize** in the sidebar (or go to claude.ai/customize) and open the **Plugins** tab.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**, and enter `alisalmukhtar-afk/layers-studio`.
3. Install **layers-studio** from it.
4. If you already have an older skill or plugin called `layers` (or any of the others), remove it so only this one runs.

Plugins on your claude.ai account also sync to Claude Code when you sign in with the same account.

## Install in Claude Code only

```
/plugin marketplace add alisalmukhtar-afk/layers-studio
/plugin install layers-studio@layers-studio
```

Then run `/plugin`, open **Marketplaces**, select **layers-studio**, and turn **auto-update** on (it is off by default for marketplaces you add yourself).

## Getting updates

Every improvement is pushed here with a higher version number.

- **Claude Code:** with auto-update on, updates arrive when a session starts. Otherwise `/plugin`, Marketplaces, layers-studio, **Update marketplace**.
- **claude.ai:** if a skill looks out of date, open Customize, Plugins, and update or re-sync the layers-studio marketplace.

## Make it yours

`layers` reads your standing taste (colours you like, layouts you hate, rules like "no emoji") from a private skill called **my-preferences** if you have one. Make it by asking Claude: "Make me a my-preferences skill from what you know about my taste", then upload it in Customize. It stays on your account; nobody else sees it.

## Tools render-studio and reverse-engineer use

Free and portable, no admin prompts; Claude Code fetches them when needed: Blender (zip from blender.org), Node, yt-dlp, ffmpeg. The skills expect them under `%USERPROFILE%\dev\tools` but work with any path. Paths that start with `%USERPROFILE%\dev\...` in the case studies are where the author kept their projects: examples, not requirements.

## For Claude, if you were asked to install this

In Claude Code, run the two commands above and tell the person how to turn on auto-update. In chat, walk the person through the Customize steps above. Never overwrite an existing skill of the same name without backing it up. Afterwards, say in one line what each skill is for.

## Licence

Shared for personal use. Renders made with these skills must credit any CC BY assets they use (render-studio says how). Real products and brands in renders are for personal use only.
