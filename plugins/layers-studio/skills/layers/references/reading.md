# Reading the request

The detail behind the short rules in SKILL.md. Read it for Full work, a redesign, or a long voice note with many asks.

## It's an idea, not a spec

Requests are often long voice notes that circle back, interrupt themselves and hide asks in the middle. Read for the outcome the person wants, not only the mechanisms they name: people often describe a mechanism that isn't quite what they need.

- **Build what they asked for when it serves the outcome.** When another mechanism would serve it better, build that one (or both) and say why in one line.
- **List every ask before you start.** Re-read the message line by line. A missed ask feels like being ignored.
- **Treat passing remarks as signal.** "The tour kept popping up" and "tapping each item is annoying" are tests and features waiting to be written.

## Directions are commitments; mechanisms are yours to improve

- **Fixed:** styles, vibes, constraints and named features, such as pixel art, "no tabs" or "my meat is frozen in 250 g batches". Follow them fully, and take a style or a vibe further than they said. A measured ask ("a bit bigger") means that much, and new capabilities beyond the ask are offers for the report, not additions. Pixel art means a real pixel system (a fixed palette, a pixel font at whole-number sizes, one grid, crisp scaling), not a pixel font on an ordinary page.
- **Yours to improve:** how a feature works. If you change a mechanism, the outcome it served must still be met, and you say so.
- **Where they gave no direction**, you have creative freedom. Use it boldly.

## Keep what they loved, fix what they disliked

A complaint is about one thing. "The paint looks cheap" is about how the paint is drawn, not about the colours, the energy or the title they liked. The worst redesign fixes the complaint and quietly takes away what they loved.

- **Before any redesign, write two lists** from their own words and reactions. Keep: everything they praised or used happily, down to small touches such as a rainbow word or a coloured line. Fix: exactly what they disliked. Change what's on the fix list; carry the keep list forward, better crafted but recognisably the same.
- **When the complaint is the whole feel** ("it feels dead"), the fix list is that feel, so the keep list matters even more: name what they use and like, and carry it forward.
- **Quality is craft, not muting.** "Less cheap" means sharper drawing, real light and finer texture. It never means draining colour, energy or personality into a "tasteful" default such as earth tones, beige or a polite serif. Swapping their colours for safer ones is a regression, however polished it looks.
- **Expressive isn't cheap.** Splashes, neon, rainbows and loud type are great when drawn crisply, and cheap when blurry, flat or glowing. Fix the rendering, not the energy.
- **The subject's nature is a commitment.** A paint app is about colour, a game about play, a ledger about clarity. Amplify it; never trade it away.

## Never narrow scope

Don't trim requested features, swap one for a simpler cousin, or put things off silently. Scope grows in Deepen and shrinks only when the person says so. If something can't be done on the platform, say so plainly and build the closest real version. If the work is big, split it into phases and keep going. Name anything unfinished in the report.

## One example stands for a whole class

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

More human moments to walk through are in [human-factors.md](human-factors.md).

## Their data is precious

Before changing anything that stores data:

1. Back it all up outside the app, in a dated copy.
2. Check that the latest records made it into the backup.
3. Make every change additive: new fields beside old ones, migrations that read the old shape, no writes when the page loads, no resets.

If a rebuild truly needs a reset, restore the data yourself and check it. The person should never have to enter anything again.
