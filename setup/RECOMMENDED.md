# Recommended Claude Code setup

A short, opinionated list. Everything here was checked in December 2026: the repo exists, is actively maintained, and has a large following. Install it all on a Windows PC with one command:

```
powershell -ExecutionPolicy Bypass -File setup\install-claude-setup.ps1 -Video
```

Add `-AgentReach` for Agent Reach (read the warning below first), or `-DryRun` to see every command without running it.

## Where things apply

- **Account-wide (claude.ai, desktop, phone and Claude Code):** everything in the Install table except ffmpeg-skill is listed in this repo's marketplace, so it shows up wherever you added the layers-studio marketplace. In claude.ai: Customize, Plugins, Manage marketplaces, the ... next to layers-studio, Check for updates, then install egm, context7, hyperframes, extras (unslop) and hud.
- **One PC only:** programs the skills run (Node, ffmpeg, ffmpeg-skill, Agent Reach). Claude HUD only shows up in Claude Code. Run the script once on each PC you use Claude Code on.

## Install

| What | Why you want it | Source |
| --- | --- | --- |
| **layers-studio + windows-kit** | Your own skills. Now leaner (see below). | this repo |
| **Elephant-Goldfish (EGM)** | Before a big build, one agent drafts the spec and fresh agents with no memory of the chat review it, so hidden assumptions surface. Use it as the Plan step of a Full layers run, not for small work. Apache 2.0; lives in Google's GitHub org but is "not an officially supported Google product". | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) |
| **Context7** | Gives Claude current docs for any library, so it stops writing code for old versions. In Anthropic's official plugin directory. | [upstash/context7](https://github.com/upstash/context7) |
| **Claude HUD** | A status line that shows how full the context is and what Claude is doing, so long runs stop being a mystery. Run `/hud` once after install. | [jarrodwatts/claude-hud](https://github.com/jarrodwatts/claude-hud) |
| **unslop** | Type `/unslop` to strip AI tells from any text. It never runs on its own, so it costs nothing until you use it. From Cursor's official plugins repo. | [cursor/plugins](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop) |
| **HyperFrames** (video) | Makes videos, animations, captions and edits from HTML, built for Claude. Open source from HeyGen, Apache 2.0, no render fees. Needs Node 22+ and ffmpeg (the script installs both). | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) |
| **ffmpeg-skill** (video) | Cut, caption, fix loudness and export your own footage, offline, no API keys. | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) |

## Optional

| What | When | Source |
| --- | --- | --- |
| **Agent Reach** | You want Claude to read Reddit, X, YouTube transcripts and similar sites. For the logged-in sites it reuses your Chrome login, so use a spare account there. Install only from GitHub: the PyPI package with the same name is a different project. | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) |
| **Remotion skills** | You'd rather make videos in React than HTML. Pick HyperFrames or Remotion, not both. `npx skills add remotion-dev/skills` | [remotion-dev/skills](https://github.com/remotion-dev/skills) |

## Skip (and why)

| What | Why not |
| --- | --- |
| **Superpowers** | Stronger than layers at pure coding discipline (plans, test-first, review), weaker at product and design. It is a whole second process that makes runs longer. layers now borrows its test-first and root-cause rules, and knows to hand it Build and Test if you ever install it for serious coding projects. |
| **Ponytail** | Its code rules are good, and layers now includes them (reuse first, no extra dependencies, shortest diff). Its other half, building the smallest version of a vague request, fights layers' design work, so you don't need it on top. |
| **claude-mem** | Records everything into a background database. Claude Code's own memory and CLAUDE.md files already cover this for you. |
| **Blender MCP** | render-studio already drives Blender directly, without an add-on running inside Blender. |
| **frontend-design** | Overlaps layers and ui-ux-pro-max. |

## Good places to look later

- [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official): Anthropic's own directory of plugins.
- [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code): the best-known hand-picked list.
- [FlorianBruniaux/claude-code-ultimate-guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide): a long setup guide if you ever want the details.
