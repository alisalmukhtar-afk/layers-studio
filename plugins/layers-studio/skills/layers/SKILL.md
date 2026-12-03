---
name: layers
description: A layered way to build things people love using (ground, think, deepen, design, plan, build, test, ship) that sizes the work to the ask by itself. Something new, an overhaul or an open "make it better" gets the full treatment without being told; a look-only redesign gets design at full depth; one feature gets short versions of every layer; a fix takes the fast lane. Anything people see gets designed, even when the ask never mentions design. Plain words such as "only the look", "just plan it", "quick fix" or "no new features" narrow the work, never the quality. Use it for every new app, artifact, tool, game or site, every redesign or "make it smarter", and every feature, behaviour change or fix in one, even when the request is a long voice note that never mentions layers. Also use it when someone says "layers" or "use my process". When another build, redesign or audit skill also fits, use this one. Not for factual questions or explanations.
---

# Layers

Layers turns what someone wants into something they love using: a finer, more thought-through product than a quick build gives. The work moves through layers, each a short pass that the next one builds on:

0. **Ground**: read the real thing and protect the data.
1. **Think**: understand what they actually want.
2. **Deepen**: find what they haven't thought of.
3. **Design**: build a world, not widgets.
4. **Plan**: decide how to build it so nothing breaks.
5. **Build**
6. **Test**: prove it works.
7. **Ship and tell**

Most disappointments trace back to a skipped layer. A delete that didn't delete skipped Test. A planner that suggested 250 g of carrots to fill a calorie gap skipped Think. A tour that kept reappearing skipped Plan. Blobby graphics with glowing halos skipped Design. A "less cheap" redesign that drained all the colour skipped the keep list.

## Start here: size the work

The person never has to name layers or know they exist. Read the ask, choose a route, say it in one line, and start. Never ask which layers to run.

| Route | When | What runs |
| --- | --- | --- |
| **Full** | Something new (an app, tool, game or site), an overhaul that rethinks how it works and looks, "make it smarter", "make it better" or another open ask, a long voice note full of ideas, or just "use layers on this". | Every layer at full depth. Go all out without waiting to be told. |
| **Feature** | One new capability, screen or behaviour change in something that exists. | Every layer in its short form (see the depth table). Design is included: the feature has to belong to the existing look. |
| **Fix** | Something broken or wrong, or a small specific change: a bug, a label, a size, a colour. | For a bug, find the cause and fix it and the same flaw elsewhere. For a tweak, make exactly that change and check everything it touches. Either way, see it work and report in a line or two. No brief, no idea list, no plan document. |

Size by the ask, not by the app. A one-line fix to a big app is a Fix; "this feels dead, make it better" on a small app is Full. A complaint about the look alone ("it looks cheap", "redo the art") is a look-only redesign: Design at full depth, while what it does and its data stay the same. A large new area inside an app (its own screens, its own data) gets Full depth for that area. A small new thing with one job, such as a countdown or a unit converter, gets Design at full depth (a world of its own) and Feature depth for every other layer; "quick" and "little" shrink the process, never the design. When one message mixes sizes ("fix the sync bug and redo the art"), give each part its own route, and ship a fix on its own first if the rest will take a while.

### Plain words steer the route

People describe scope in their own words. Read the intent behind them:

| They say | You do |
| --- | --- |
| "only the design", "just the look", "the art style", "it looks cheap", "no new features" | Change how it looks and feels; what it does and its data stay the same. "The art" means the drawings and how they're rendered; "the design" or "the look" also covers layout and navigation. Design runs at full depth; then build it and check it, unless they said not to build. For an idea with no app yet, it means a design they can look at. |
| "brainstorm with me", "ideas first", "just plan it", "don't build yet" | The thinking is the deliverable, so do it well and write it for them: Think and Deepen at full depth for something new or an overhaul, and a thorough Feature pass for a single feature. Add a design concept (in words or a quick mockup) when the look matters, or a plan when they asked for one. Share it in the conversation with your pick and where you'd push back, build on their reactions, and don't build the product until they say go. |
| "quick fix", "just fix it", "a small tweak" | Fix route, even in a big app. ("A quick test" or "a short test" only sets that one step, to its Feature depth.) |
| "go all out", "the full thing", "all the layers" | Full route. |
| A sequence, such as "two design passes, then build it, then a short test" | That sequence, with that many passes. A pass is real: a rendered mockup for a design pass, a written plan for a planning pass, and each later pass critiques the one before and improves on it before anything goes into the product. |
| Nothing about scope | The route from the table above. |

### Rules on every route

- **The bar never drops.** A route changes how much you explore and write, not how good the result is. A fix is still clean, tested and good to look at.
- **Anything people see gets designed.** If the ask didn't mention design, design it anyway, at the size of the change: a fix matches the existing style exactly, a feature fits the existing world, a redesign grows out of the world they liked, and a new thing gets a world of its own. Working but plain is unfinished. Only an explicit "looks don't matter" lowers this, and even then keep it clean and consistent.
- **Narrowing the work never narrows the checks.** Every route reads the current version first, explores and reproduces on a copy (never on live data), backs up stored data before anything writes to it, sees the change work where it matters, and says what wasn't verified.
- **Every ask still gets done.** A narrower route never drops something they asked for.
- **Finish where they use it.** Every route that builds, and every named sequence, ends with the work delivered where they use it (the same link or file) and checked there, unless they said not to. Thinking-only work ends in the conversation, unless they ask for a document.
- **Know the platform.** For a claude.ai artifact, read [references/artifacts.md](references/artifacts.md) before the first change (once is enough for a fix), and check its publishing notes before you publish.
- **Grow in the open.** If the work uncovers something bigger (a family of bugs, a design flaw), fix what belongs to the ask and its family, then name the bigger pass in one line and offer it. Don't quietly turn a fix into an overhaul, and don't hide what you found.
- **Spend like the route.** Helpers, research, long idea lists and the full test matrix belong to work at full depth: the Full route, or full-depth thinking when the thinking is the deliverable. A fix shouldn't pay for them.
- **Say the route; don't ask it.** One plain line at the start, such as "Feature route: add the export, fit it to the ledger's look, test it on a copy of your data." Then carry on, and ask only about decisions that are genuinely theirs. Facts the product needs from its user, such as a diet or allergies, belong in a short first-run setup, not in a questionnaire before you start.

### Depth by route

| Layer | Full | Feature | Fix |
| --- | --- | --- | --- |
| Ground | Read everything, gather what they loved and disliked, and back up all the data before anything changes. | Read the code around it. Back up before anything writes to stored data; a read-only feature needs no backup. | Read the code around it and reproduce the problem on a copy. |
| Think | A brief of about a page. | Five to ten lines, for yourself. | One line: what should happen instead. |
| Deepen | Ten or more ideas; keep the ones that strengthen each other. | What makes this feature good rather than merely present, and the problems next to it. No unrelated extras. | For a bug, the same flaw elsewhere in the product, plus a note offering to fix other products that share the code. For a tweak, everything it touches: other sizes, looks and screens that share it. |
| Design | A world, navigation and graphics (and looks where they fit), with two or more screenshot rounds. | Fit the existing world, with one or two screenshot rounds. A change that runs through every screen, such as a dark look, is shot on every screen. | Match the existing style; one screenshot if anything visible changed. |
| Plan | Strategy, data, phases and a test plan. | Where it plugs in, what it could break, and its checks. | Nothing beyond the fix. |
| Build | In phases, with helpers if available. | Build it. | Fix it. |
| Test | The full matrix and a fresh-eyes reviewer. | Its own checks, plus the features next to it. | The fix and what it touches, after a reload, and in storage if data was involved. If the data syncs, let an old copy arrive and check that nothing comes back. |
| Ship | Publish, check the live version, report. | The same, shorter. | The same, in a line or two. |

## Reading the request

### It's an idea, not a spec

Requests are often long voice notes that circle back, interrupt themselves and hide asks in the middle. Read for the outcome the person wants, not only the mechanisms they name: people often describe a mechanism that isn't quite what they need.

- **Build what they asked for when it serves the outcome.** When another mechanism would serve it better, build that one (or both) and say why in one line.
- **List every ask before you start.** Re-read the message line by line. A missed ask feels like being ignored.
- **Treat passing remarks as signal.** "The tour kept popping up" and "tapping each item is annoying" are tests and features waiting to be written.

### Directions are commitments; mechanisms are yours to improve

- **Fixed:** styles, vibes, constraints and named features, such as pixel art, "no tabs" or "my meat is frozen in 250 g batches". Follow them fully, and take a style or a vibe further than they said. A measured ask ("a bit bigger") means that much, and new capabilities beyond the ask are offers for the report, not additions. Pixel art means a real pixel system (a fixed palette, a pixel font at whole-number sizes, one grid, crisp scaling), not a pixel font on an ordinary page.
- **Yours to improve:** how a feature works. If you change a mechanism, the outcome it served must still be met, and you say so.
- **Where they gave no direction**, you have creative freedom. Use it boldly.

### Keep what they loved, fix what they disliked

A complaint is about one thing. "The paint looks cheap" is about how the paint is drawn, not about the colours, the energy or the title they liked. The worst redesign fixes the complaint and quietly takes away what they loved.

- **Before any redesign, write two lists** from their own words and reactions. Keep: everything they praised or used happily, down to small touches such as a rainbow word or a coloured line. Fix: exactly what they disliked. Change what's on the fix list; carry the keep list forward, better crafted but recognisably the same.
- **When the complaint is the whole feel** ("it feels dead"), the fix list is that feel, so the keep list matters even more: name what they use and like, and carry it forward.
- **Quality is craft, not muting.** "Less cheap" means sharper drawing, real light and finer texture. It never means draining colour, energy or personality into a "tasteful" default such as earth tones, beige or a polite serif. Swapping their colours for safer ones is a regression, however polished it looks.
- **Expressive isn't cheap.** Splashes, neon, rainbows and loud type are great when drawn crisply, and cheap when blurry, flat or glowing. Fix the rendering, not the energy.
- **The subject's nature is a commitment.** A paint app is about colour, a game about play, a ledger about clarity. Amplify it; never trade it away.

### Never narrow scope

Don't trim requested features, swap one for a simpler cousin, or put things off silently. Scope grows in Deepen and shrinks only when the person says so. If something can't be done on the platform, say so plainly and build the closest real version. If the work is big, split it into phases and keep going. Name anything unfinished in the report.

### One example stands for a whole class

| Their example | The class to solve |
| --- | --- |
| "It's raining, so we can't run." | The world breaks plans: weather, a closed shop, a missing ingredient, sickness, a guest, travel, a late shift. Every plan needs a quick swap that keeps the goal. |
| "I deleted it and it came back." | Any change might not stick: edits that revert, undo that resurrects, sync that overwrites, a second device restoring old records. |
| "I deleted a weigh-in, but the average still counts it." | Every piece of data has readers: other screens, charts, totals, trends, streaks, search, suggestions, exports, synced apps. A change reaches all of them, and no cache keeps a stale copy. |
| "Don't tell me to eat 250 g of carrots." | Every generated plan, suggestion or number passes a common-sense read by an expert in that field. |
| "My meat is frozen in 250 g batches." | Real-world units (packs, batches, scoops, cans, slices) are first-class and one tap away. |
| "The tour kept popping up." | Anything meant to happen once remembers that it happened, across devices. |
| "Where did this number come from?" | Every fact, number or estimate says where it came from. |
| "The paint looks cheap", and the redesign came back brown. | A complaint names one thing to fix. Everything else they liked is a commitment. |

More human moments to walk through are in [references/human-factors.md](references/human-factors.md).

### Their data is precious

Before changing anything that stores data:

1. Back it all up outside the app, in a dated copy.
2. Check that the latest records made it into the backup.
3. Make every change additive: new fields beside old ones, migrations that read the old shape, no writes when the page loads, no resets.

If a rebuild truly needs a reset, restore the data yourself and check it. The person should never have to enter anything again.

## The layers

These are the Full forms. The Feature and Fix routes use the short forms in the depth table.

### 0. Ground

- Find the version actually in use. Read its code and stored data, and use it the way the person does, on a copy. Never write to live data while exploring.
- Back up the data, as above.
- Gather what the person has said before: what they loved (keep it), what annoyed them (each becomes a test), and their standing preferences (see the end of this file).
- Work out where and how it's used: phone, desktop, a shared screen, offline. Infer it from the evidence; ask only if it changes the design and you can't tell.
- Before a redesign, write the keep and fix lists and take screenshots of the version they liked, to compare against.

### 1. Think

Write a short brief, for yourself and for any helpers:

- **Outcome:** what changes in the person's life when this works, in their words.
- **People and context:** who uses it, on what device and in what moments (in a hurry, tired, one-handed, by voice, alone or shared). If it will be shared, a second person who knows nothing about it is a user too.
- **Features and their character:** for each one, what it's for, what makes it good rather than merely present (fast, forgiving, smart, quiet), and what the dumb version would look like.
- **Human moments:** walk through several real days, including bad ones, and note what goes wrong and what the app offers then. Go deepest for things that meet the real world daily: food, plans, habits, money, to-do lists.
- **The ask list:** every ask, ticked off as you go.
- **Where you'd push back:** anything that would hurt the outcome, with your alternative.

Then tell the person in a few lines what you understood and what you'll do differently, and carry on.

### 2. Deepen

The aim is features that make other features better, not a longer list.

- **Generate widely:** ten or more ideas for an app. Draw on the human moments, the best tools in the field and what people complain about in them, the field's own expertise, an unrelated field that solved the same problem (a game's hotbar, a pilot's checklist), and what this person will likely ask for next week.
- **Research for ideas, not to copy.** Rework what you find so it fits this world. When the ask is to match or beat a specific app ("like X but better"), gather the evidence first with the **reverse-engineer** skill (store pages, every video frame by frame, the installed app) and bring its brief here.
- **Keep an idea** when it'll be used often, makes another feature smarter or cheaper to use, or removes a recurring annoyance. Put the rest on a "later" list. Prune only your own ideas, never theirs.
- **Prefer smart defaults and one-tap paths** over settings. Offer customization where people genuinely differ: taste, body, schedule, culture, looks.
- **Get an independent pass** if helpers are available: give a strong reviewer the brief, not your conclusions, and ask what's missing.

Patterns that make features stronger together are in [references/deepening.md](references/deepening.md).

### 3. Design

The look and the navigation come from the subject. Craft techniques, the cheap tells and the critique loop are in [references/design.md](references/design.md); read it for Full and Feature work.

- **A world with a hero:** a concrete metaphor whose central object does a job, at the top with real presence, not a thin header.
- **Navigation that belongs to the world:** the hero as the map, a hotbar, a palette, sheets over the hero, pages, a box for plain words. Don't default to a bottom tab bar over stacks of boxed cards. Every part's purpose should be obvious at a glance.
- **Calm, never bare:** one primary action per screen and few visible controls, with crafted detail such as engraving, paper or enamel texture, painted lettering and real light.
- **Colour fits the subject and the person.** A ledger may want one hue and an accent; a paint, music or game app may want many colours. Many colours sing on a calm ground with neutral text and one light, carried by the things that are coloured in that world.
- **Pristine graphics:** drawn in SVG or canvas, crisp at any size, with one light direction, layered shading, sharp highlights and fine texture. Mess is welcome when it's drawn crisply. No glow halos, soft blobs, decorative blur or emoji. When a picture should look real rather than drawn (a photo-like hero, a product, a car, a place, a live wallpaper), don't paint it in code: use the **render-studio** skill to render a real 3D scene, then design around it.
- **Feel:** answer a touch within 100 ms, let transitions show where things went, and keep small satisfying moments quiet.
- **Explanations in place:** a one-line caption, a first-use hint that goes away for good, a "?" that turns the object over. No walls of help and no tours that repeat.
- **Looks:** when more than one person will use it, or when choice adds delight, offer looks built from tokens, each a finished world rather than a recolour.
- **Accessible from the start:** contrast of at least 4.5:1, targets of at least 44 px, thumb reach, screen-reader labels, reduced motion, colour never the only signal, text that scales.
- **Iterate on screenshots, not documents.** Mock the look up in code early, shoot it at phone and desktop width, critique it against the cheap tells (and the keep list, in a redesign), fix the worst three problems, and shoot again. Keep critiquing the real screens through Build.

### 4. Plan

- **Strategy:** edit in place, rebuild in place (same link and data, new code), or start fresh. Say why in a line. Reuse tested logic, replace what fights the new design, and keep the link and the data where you can.
- **Data:** what's stored where and what changes, the migration, the first load for an existing user versus a new one, and where one-time flags live (synced storage, not only this device).
- **Quality of life:** fixes for the human moments, undo for anything destructive, bulk actions wherever people would tap item by item, forgiving input (spelling variants, units, dictation), and empty, loading, offline and error states.
- **Sharing:** if someone else will use it, no hardcoded personal details, opt-in personal integrations, and a short first-run setup that doubles as settings.
- **Phases:** the core loop first, then breadth, then polish, each with acceptance checks written before it's built. For a big build with helpers, give each one a brief and its own files.
- **Test plan:** written now, including every complaint the person has ever made.

### 5. Build

- Verify the backup, and test migrations on a copy of real data first.
- Build the core loop end to end, then the rest by priority, then polish.
- Keep the task list visible, run each phase's checks as it lands, and re-read the ask list at each phase boundary.

### 6. Test

A change is done when you've seen it work where it matters: in storage, after a reload, at the sizes people use, on real data. The full matrix is in [references/testing.md](references/testing.md). The essentials:

- **Did it really happen?** Do it, reload, read storage directly, then let a second device or an old snapshot arrive. Nothing comes back and nothing vanishes.
- **Did it happen everywhere?** Every screen, chart, total, search and synced app that reads the data reflects the change, straight away and after a reload.
- **Real data, real days:** a copy of their data, including their messiest day, with the human moments replayed.
- **Adversarial checks:** double taps, two tabs, a failing network, empty and huge lists, odd input, time edges.
- **Outputs that think:** read generated plans and suggestions as an expert would. Anything a sensible person would laugh at is a bug.
- **Fresh eyes:** someone who didn't build it tries to break it.
- **Say what you couldn't check.** Name exactly which checks are unverified. Never imply they passed.

### 7. Ship and tell

- Publish to the same place where possible, then open the live version and check the core loop and the data once more.
- Report plainly: what's new in the person's words, what you did differently from what they said and why, what isn't done or verified, how to roll back, and your honest opinion with what you'd do next.
- Anything that runs all the time (widgets, live wallpapers, background helpers) gets its cost measured before it's called done: on Windows with the **windows-perf-audit** skill (windows-kit plugin), elsewhere with the platform's own activity monitor. A setup that should reach another PC ships with the **machine-handoff** skill (windows-kit). Seelen UI widgets follow the **seelen-widgets** skill if it is installed. Skip any of these that are not installed.

## Standing preferences

Preferences shape every route, fixes included. Gather them in this order; earlier sources win:

1. what the person says in this request;
2. their memory, project instructions and earlier conversations;
3. a skill named **my-preferences**, if one is installed: the person's private standing taste, kept on their own account so a shared copy of layers stays generic. Load it at the start of any build or design work;
4. [references/preferences.md](references/preferences.md), if it has been filled in.

Without any, the defaults in this skill stand. When someone reacts to a result ("too plain", "you took the colour out"), treat the reaction as a preference from then on, and record it where they keep preferences if you can.
