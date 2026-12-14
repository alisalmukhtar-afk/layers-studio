---
name: layers
description: A layered way to build apps, artifacts, tools, games and sites people love (ground, think, deepen, design, plan, build, test, ship), sized to the ask so a fix stays quick and a new product gets the full treatment. Use it when building something new, redesigning, adding a feature, or fixing something in an app or artifact, and when someone says "layers" or "use my process". Not for factual questions, explanations, or code with no user-facing result.
---

# Layers

Layers turns what someone wants into something they love using. The work moves through short passes, each building on the last:

0. **Ground**: read the real thing and protect the data.
1. **Think**: understand what they actually want.
2. **Deepen**: find what they haven't thought of.
3. **Design**: build a world, not widgets.
4. **Plan**: decide how to build it so nothing breaks.
5. **Build**
6. **Test**: prove it works.
7. **Ship and tell**

Most disappointments trace back to a skipped layer: a delete that didn't delete skipped Test; a planner suggesting 250 g of carrots skipped Think; blobby glowing graphics skipped Design; a "less cheap" redesign that drained the colour skipped the keep list. Most *slow* runs trace back to the opposite: running a layer deeper than the ask needed. Both are failures.

## Size the work first

Read the ask, pick a route, say it in one line, and start. Never ask which layers to run.

| Route | When |
| --- | --- |
| **Full** | A brand-new app, tool, game or site; an overhaul that rethinks how it works; or the person says "go all out", "the full thing", "use layers on this". |
| **Feature** | One new capability, screen or behaviour change. Also the default for open asks on something that exists ("make it better", "it feels dead", a long voice note of ideas): do a strong Feature pass on the two or three changes that matter most, then offer the Full pass in one line. |
| **Fix** | A bug, or a small specific change (a label, a size, a colour). Find the cause, fix it and the same flaw elsewhere, see it work, report in a line or two. No brief, no idea list, no plan. |

- A complaint about the look alone ("it looks cheap", "redo the art") is a **look-only redesign**: Design at full depth, behaviour and data untouched, everything else at Feature depth.
- A small new thing with one job (a countdown, a converter) gets Design at full depth and Feature depth everywhere else.
- When a message mixes sizes, route each part on its own and ship the fix first.
- "Brainstorm", "just plan it", "don't build yet": the thinking is the deliverable. Do Think and Deepen well, share it in the conversation with your pick, and don't build until they say go.
- A named sequence ("two design passes, then build, then a short test") is followed exactly.

## Budgets (the part that keeps runs short)

The bar never drops on any route; what changes is how much you explore and write. Stay inside these unless the person asks for more:

| Layer | Full | Feature | Fix |
| --- | --- | --- | --- |
| Ground | Read the code and data in use; back up stored data before any write. | Read the code around it; back up only if it writes stored data. | Reproduce on a copy. |
| Think | A brief of at most half a page, in your head or a scratch note. Tell the person 3 to 5 lines of what you understood. | Five lines, for yourself. | One line. |
| Deepen | Up to 8 ideas; keep the 3 or 4 that strengthen each other. Their ideas are never pruned. | What makes this feature good, and its neighbours' problems. No extras. | The same flaw elsewhere; everything the tweak touches. |
| Design | A world, navigation, graphics. At most 2 screenshot rounds (a 3rd only if the 2nd still shows a cheap tell). | Fit the existing world; 1 screenshot round (2 if it touches every screen). | Match the style; 1 screenshot if anything visible changed. |
| Plan | Data, migration, phases, test list: a short list, not a document. | Where it plugs in and what it could break. | Nothing. |
| Build | Core loop first, then breadth, then polish. Helpers only for builds too big for one pass. | Build it. | Fix it. |
| Test | The essentials below plus [references/testing.md](references/testing.md). One fresh-eyes reviewer if helpers exist. | Its own checks plus the features next to it. | The fix, after a reload, and in storage if data was involved. |
| Ship | Publish, check live, report. | Same, shorter. | A line or two. |

**Stop rule:** end a layer as soon as another pass would not visibly change what the person gets. Don't re-read files you've already read, don't write documents nobody asked for, and don't run research for a Feature or Fix.

**Read references only when the route needs them:** [references/design.md](references/design.md) for Full and look-only work; [references/reading.md](references/reading.md) for Full work, redesigns and long voice notes; [references/testing.md](references/testing.md) for Full; [references/artifacts.md](references/artifacts.md) once before changing a claude.ai artifact; [references/deepening.md](references/deepening.md) and [references/human-factors.md](references/human-factors.md) for Full only.

## Rules on every route

- **Every ask gets done.** Re-read the message and list every ask, including passing remarks ("the tour kept popping up" is a bug report). A narrower route never drops one.
- **Directions are commitments; mechanisms are yours.** Styles, vibes, constraints and named features are followed fully. How a feature works is yours to improve, as long as the outcome they wanted is met and you say what you changed.
- **Keep what they loved.** Before a redesign, write a keep list and a fix list from their own words. Change only the fix list. Quality is craft, not muting: never drain colour or energy into a "tasteful" default.
- **One example stands for a class.** "I deleted it and it came back" means every change must stick everywhere: after reload, across devices, in every chart, total and cache.
- **Anything people see gets designed**, at the size of the change. Working but plain is unfinished.
- **Their data is precious.** Back up before any write, make changes additive, never reset. Explore on a copy, never on live data.
- **Finish where they use it.** Deliver to the same link or file and check it there.
- **Grow in the open.** Fix what belongs to the ask; name anything bigger in one line and offer it. Don't silently turn a fix into an overhaul.
- **Say the route; don't ask it.** Ask only about decisions that are genuinely theirs.

## Design essentials

- A world with a hero: a concrete metaphor whose central object does a job. Navigation that belongs to that world, not a default tab bar over boxed cards.
- Calm, never bare: one primary action per screen, crafted detail, real light.
- Pristine graphics in SVG or canvas: one light direction, sharp highlights, no glow halos, soft blobs, decorative blur or emoji.
- Use **render-studio** only when the person asked for something photoreal or the hero clearly must look like a photo; it is slow, so don't reach for it by default.
- Accessible: 4.5:1 contrast, 44 px targets, labels, reduced motion, colour never the only signal.
- Iterate on screenshots, not documents: shoot at phone and desktop width, fix the worst three problems, shoot again, within the budget above.

## Build essentials

Layers decides *what* to build; the code that delivers it stays small. Ambitious product, lean code:

- Reuse first: a helper or pattern already in the codebase, then the platform or standard library, then an installed dependency. Never add a dependency for a few lines.
- No abstraction, option, config or "for later" code that the plan doesn't need. The shortest diff that fully delivers the feature, including the callers and tests it touches, wins.
- Bugs: find the root cause before editing, check every caller of what you touch, and fix it once in the shared code. In a codebase that has tests, write a test that fails first, then make it pass.
- Never cut validation, error handling that protects data, security or accessibility to save lines.

**If Superpowers or Ponytail is installed**, don't run their process on top of this one. In a code repository, Superpowers' planning and test-first skills may run the Build and Test layers. Ponytail's code rules match the ones above, but its "smallest version of a vague request" never trims the product that Think, Deepen and Design chose.

## Test essentials

A change is done when you've seen it work where it matters:

- **Did it really happen?** Do it, reload, read storage. Nothing comes back, nothing vanishes.
- **Did it happen everywhere?** Every screen, total and synced copy that reads the data reflects it.
- **Outputs that think:** read generated plans and numbers as an expert would.
- **Say what you couldn't check.** Never imply an unverified check passed.

## Ship and tell

Report plainly: what's new in their words, what you did differently and why, what isn't done or verified, how to roll back, and what you'd do next. Anything that runs all the time gets its cost measured (on Windows with **windows-perf-audit**); a setup for another PC ships with **machine-handoff**. Skip any that aren't installed.

## Standing preferences

Earlier sources win: what they say now; their memory and project instructions; a **my-preferences** skill if installed (load it at the start of build or design work); [references/preferences.md](references/preferences.md) if filled in. When someone reacts to a result ("too plain"), treat it as a preference from then on.
