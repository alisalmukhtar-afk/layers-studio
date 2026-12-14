# Layers Studio

Claude skills that make Claude build things properly and make graphics look real. Add this repo once and you get every improvement automatically. Two plugins: **layers-studio** (everyone, any OS) and **windows-kit** (only if you use Windows).

### layers-studio

| Skill | What it does |
| --- | --- |
| **layers** | A process for building apps, artifacts, tools, games and sites people love: it sizes the work by itself (full build, feature or fix) and runs think, deepen, design, plan, build, test and ship. Anything people see gets designed. |
| **render-studio** | Photoreal graphics: real 3D scenes rendered in Blender Cycles with free CC0 and CC BY models and lighting, finished like a photograph, with subtle live motion when wanted. Best in Claude Code; in chat it falls back to a clean real-time 3D scene. |
| **reverse-engineer** | Studies an existing app from its store page, every promo video (frame by frame) and the installed program, then writes a brief for building a better version. |
| **idea-forge** | Generates, stress-tests and develops original ideas into a scored concept brief. |
| **grill-me** | Questions you round by round until every branch of a plan is settled. |
| **to-spec** | Turns the conversation into a written spec. |
| **studio-crew** | A virtual product studio (producer, PM, designer, architect, engineer, QA) from idea to working build. |
| **level-up** | Audits an existing app or artifact and upgrades it without losing data. |
| **launch-lab** | Positioning, first users and a launch plan for something already built. |
| **ui-ux-pro-max** | A UI and UX rulebook for designing and reviewing interfaces. |

### windows-kit (Windows only)

| Skill | What it does |
| --- | --- |
| **windows-perf-audit** | Measures what really uses a Windows PC's RAM, CPU and GPU, explains it plainly, and cleans up safely. |
| **machine-handoff** | Packages a whole setup so Claude on another PC can rebuild it exactly, and moves it there. |

The skills point at each other: layers calls render-studio when a picture should look real and reverse-engineer when you want to beat an app. Also good with them: the UI Design Review plugin by UXKIN (github.com/uxkin/agent). Credits for adapted skills are in [NOTICES.md](NOTICES.md).

## Recommended extras

[setup/RECOMMENDED.md](setup/RECOMMENDED.md) lists the other Claude Code plugins and tools worth having (and the ones to skip), with a one-command Windows installer: `powershell -ExecutionPolicy Bypass -File setup\install-claude-setup.ps1 -Video`.

## Install once (Claude chat, desktop, Cowork)

On a paid plan:

1. Open **Customize** in the sidebar (or go to claude.ai/customize) and open the **Plugins** tab.
2. Click **Add**, then **Add marketplace**, then **Add from a repository**, and enter `alisalmukhtar-afk/layers-studio`.
3. Install **layers-studio** from it (and **windows-kit** if you use Windows).
4. If you already have an older skill or plugin called `layers` (or any of the others), remove it so only this one runs.

Plugins on your claude.ai account also sync to Claude Code when you sign in with the same account.

## Install in Claude Code only

```
/plugin marketplace add alisalmukhtar-afk/layers-studio
/plugin install layers-studio@layers-studio
/plugin install windows-kit@layers-studio      (Windows only)
```

Then run `/plugin`, open **Marketplaces**, select **layers-studio**, and turn **auto-update** on (it is off by default for marketplaces you add yourself).

## Getting updates

Every improvement is pushed here with a higher version number.

- **Claude Code:** with auto-update on, updates arrive when a session starts. Otherwise `/plugin`, Marketplaces, layers-studio, **Update marketplace**.
- **claude.ai:** "Sync automatically" can take hours to notice a change. To get it now: Plugins, **Add**, **Manage marketplaces**, the **...** next to layers-studio, **Check for updates**. The plugin's Files tab shows the version you have ("Layers studio 1.1.1 · synced ...").

## Make it yours

`layers` reads your standing taste (colours you like, layouts you hate, rules like "no emoji") from a private skill called **my-preferences** if you have one. Make it by asking Claude: "Make me a my-preferences skill from what you know about my taste", then upload it in Customize. It stays on your account; nobody else sees it.

## Tools render-studio and reverse-engineer use

Free and portable, no admin prompts; Claude Code fetches them when needed: Blender (zip from blender.org), Node, yt-dlp, ffmpeg. The skills expect them under `%USERPROFILE%\dev\tools` but work with any path. Paths that start with `%USERPROFILE%\dev\...` in the case studies are where the author kept their projects: examples, not requirements.

## For Claude, if you were asked to install this

In Claude Code, run the two commands above and tell the person how to turn on auto-update. In chat, walk the person through the Customize steps above. Never overwrite an existing skill of the same name without backing it up. Afterwards, say in one line what each skill is for.

## Licence

Shared for personal use. Renders made with these skills must credit any CC BY assets they use (render-studio says how). Real products and brands in renders are for personal use only.
