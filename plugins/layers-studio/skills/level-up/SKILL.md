---
name: "level-up"
description: "Audit an existing artifact, app, page or tool and upgrade it: deeper functionality, smarter behavior, much better UI/UX, cleaner code, without losing data. Use for 'improve this', 'this is too basic', 'make it smarter', 'redesign X', 'audit my artifact'."
---

# Level Up

Take something that works but feels simple, and make it something the user is proud of. Audit → Envision → Prioritize → Rebuild → Verify → Ship. Never lose the user's data or the things they already like.

## 0. Find and read the real thing
- Locate it: an artifact link, a name (search the user's artifacts by title), a file, or a repo. If several match, ask which.
- Read the **actual current version** in full (code, data files, stored state), not a memory of it. Note the version id so the upgrade can be published against it and the old one stays recoverable.
- Use it like a user would: open it, click through the main flow, add/edit/delete something, try it on a phone width and in dark mode, if a way to view it exists.
- Ask at most 2 questions, in one message: "What do you use it for day to day?" and "What annoys you most?" If the user is away, infer from the artifact and say what you assumed.

## 1. Audit (scorecard)
Score 1–5 with one line of evidence each:
1. **Core job**: does it do the main thing well, with few steps?
2. **Depth**: missing features a power user would expect (recurrence, search, filters, undo, bulk edit, export, history, keyboard shortcuts)?
3. **Smarts**: does it think for the user? (defaults, auto-scheduling, suggestions, natural-language input, summaries, reminders, detecting conflicts/overload)
4. **UX flow**: friction, dead ends, empty states, error states, first-run experience, feedback after actions.
5. **UI craft**: hierarchy, typography, spacing, color, motion, consistency, does it look designed or default?
6. **Data & state**: does data persist reliably? (localStorage is per-browser and fragile; check what persistence capabilities the platform offers.) Any risk of loss?
7. **Code health**: structure, duplication, bugs, performance, accessibility (focus states, contrast, labels).
Show the scorecard compactly, worst areas first. Be blunt.

## 2. Envision: 3 upgrade directions
Propose three distinct directions, each a short paragraph with a name, not just a feature list:
- **Polish**: same product, done properly (UX fixes, design system, reliability).
- **Power**: depth features for daily heavy use.
- **Smart**: makes it think. Examples: natural-language quick add ("gym tomorrow 7pm 1h"), auto-planning the day around fixed blocks, weekly review/summary, streaks and stats, energy/priority-aware ordering, AI suggestions where the platform offers a way for the page to ask Claude.
For each: the 'wow' moment, what changes, effort (S/M/L).
Recommend one (or a mix) and say why. Let the user pick; default to your recommendation if they say "just go".

## 3. Prioritize
Build a ranked list: impact × frequency of use ÷ effort. Must-do bugs and data-safety fixes always come first. Anything not in this round goes to a **Later** list.

## 4. Rebuild
- **Data first**: keep every existing record. If the storage format changes, write a migration that reads the old format and upgrades it; never silently reset. If the platform offers durable storage that the page can declare, prefer it over localStorage for anything that matters.
- **Design**: define a small token system (colors, type, spacing) before restyling, and apply it everywhere. One signature detail specific to the subject.
- **Structure**: refactor into clear sections or modules; remove duplication.
- **Features**: build in priority order, core loop first, polish last.
- Keep what the user said they like. Don't rename things they rely on without saying so.

## 5. Verify (adversarial)
Check against the scorecard and the chosen direction: every old feature still works, old data loads, new features work end-to-end, empty/error/first-run states, phone width, dark mode, keyboard use. If subagents are available, have a fresh reviewer that didn't build it try to break it. Fix critical issues before shipping.

## 6. Ship
Publish as a **new version of the same artifact** (so the link stays the same and history keeps the old version), or as a new file next to the original if it's a file. Then give:
- a before/after scorecard (one line per area),
- what's new (max 6 bullets, user's words not code words),
- the Later list,
- how to roll back if they don't like it.

## Rules
- Never destroy data. Never overwrite without a recoverable previous version.
- Upgrades should feel like the same tool, grown up — unless the user asked for a full redesign.
- Health, money or personal data inside the artifact stays local to it; don't send it anywhere new without asking.