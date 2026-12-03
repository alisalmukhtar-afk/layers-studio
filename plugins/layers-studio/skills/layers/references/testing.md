# Testing

How much of this to run depends on the route. Full work runs all of it. A feature runs its own checks, plus the checks for the features next to it. A fix reproduces the problem, fixes it, checks its siblings, and confirms the result in storage and after a reload.

## Did it really happen?

Run these steps for every action: create, edit, delete, reorder, undo, redo, bulk action and import.

1. Do the action in the UI.
2. Reload and check the UI.
3. Read storage directly and check the record.
4. Simulate another device: deliver an old snapshot or a simultaneous edit. Check that nothing comes back and nothing is lost.
5. Undo, reload and check again.
6. Repeat the steps offline, then come back online.
7. Follow the data downstream. List every place that reads it: other screens and tabs, charts, averages, totals, trends, streaks, search results, recents, usuals and suggestions, the planner, exports, and other apps it syncs to. After the action, and again after a reload, check each one. A weigh-in deleted from its list must also leave the chart, the trend and the average, and the copy sent to any linked app.
8. Check caches. Anything memoised, indexed or precomputed (a search index, a history cache, a cached drawing, a "last 14 days" summary) must be rebuilt or invalidated by the change, never left holding the old value.

## Real data

- **Use a copy.** Load a copy of the person's actual data into the test harness. Never test on live data.
- **Use strict mocks.** Mocks must enforce the platform's real rules (path shapes, write limits, versions), so the harness fails where the real platform would.
- **Include the extremes:** their messiest day and their longest list.

## Scenario scripts

Turn the human moments from the Think layer into scripts, such as:

- a rain day;
- a guest;
- a missed meal;
- eating out;
- logging yesterday;
- coming back after two weeks;
- the first run as a stranger;
- switching looks halfway through a day.

## Adversarial checks

- **Rough handling:** double taps, rapid toggles, two tabs open, the back button in the middle of a flow.
- **Network and storage:** slow and failing networks, offline edits, storage refusing a write.
- **Sizes:** an empty state, one item, a thousand items, very long names.
- **Odd input:**
  - typos;
  - American and British spellings;
  - numbers spoken as words;
  - emoji;
  - right-to-left text;
  - units;
  - zero and negative amounts.
- **Time edges:** midnight, the app's own day boundary, time-zone changes, a date far in the past or future.
- **Kinds of user:** a first run, a returning user, and a user moving over from an old version.
- **One-time things** stay one-time across reloads and devices.

## Visual checks

- **Screenshots.** Take screenshots of every screen and state:
  - at phone size with touch, and at desktop size;
  - in light and dark;
  - in each look.
- **Check them against:**
  - the cheap tells in [design.md](design.md);
  - accessibility: contrast, target size, focus order, labels.

## Generated outputs

For anything the app generates, such as plans, suggestions or totals:

- **Read a batch as an expert would.** For a week planner, read several full weeks.
- **Check:**
  - bounds: no absurd amounts;
  - variety: no repeats a person would notice;
  - realism: dishes people actually cook;
  - targets: they are met.
- **Check that the reasons shown are true.**

## Fresh eyes

Give a reviewer who didn't build it the brief, the build and the test list, and ask them to break it. Don't give them your conclusions.

## Regression

Keep every past complaint as a permanent test. Re-run all the test suites before shipping.
