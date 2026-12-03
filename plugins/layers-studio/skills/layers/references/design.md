# Design craft

## Worlds and heroes

Pick a world that belongs to the subject, and a hero object that does a job:

| Subject | World and hero |
| --- | --- |
| A daily planner | A calendar leaf with a sun arc |
| A shared day plan | A game screen of the current moment, with a dialogue box |
| Drawing practice | A painter's palette as the navigation, and a mural that fills in |
| Money | An engraved banknote |
| Vocabulary | A card cabinet with drawers |
| Medical case practice | A clipboard, stamps and a fever chart |
| Food | A table setting, a plate, a lunch carrier, a pantry shelf, or a ring that fills like a glaze |

Let the world decide the shapes, materials, type and motion. Draw the hero with the most care. These are starting points for something new; in a redesign, grow the world they already have rather than swapping it.

## Navigation without tabs and cards

- **The hero is the map.** Tap parts of it to go there.
- **A hotbar.** A row of slots for times, meals or tools; the selected slot opens below.
- **A palette, a dial or a wheel** for a handful of destinations.
- **Sheets and drawers** that slide over the hero and back, keeping the person's place.
- **Pages.** Turn a leaf to see yesterday. Flip the object to see help or settings.
- **A timeline** to scrub through a day or a week.
- **A box for plain words**, for anything else.

Lists are fine when they're the content; they just don't need a box around every row. Separate rows with rules, spacing, type and small drawn marks.

## Pristine rendering

- **Crisp edges.** Draw in SVG, or on a canvas at the device's pixel ratio, so edges stay sharp at any size.
- **One light source**, usually top left, for everything: highlights on the top-left edges, shade on the bottom right.
- **Build form in layers:**
  1. a base fill;
  2. a shading gradient that follows the form;
  3. a crisp highlight shape, not a blur;
  4. a rim light;
  5. a contact shadow (tight and dark), then an ambient shadow (wide and faint).
- **Gloss** is a sharp, shaped highlight plus reflected light on the shadow side. That reads as shiny paint rather than flat colour.
- **Texture at low contrast.** Texture should be felt, not noticed. Options:
  - fine noise (SVG feTurbulence at low opacity, with a blend mode);
  - paper fibre;
  - enamel speckle;
  - engraving lines: hatching or guilloche patterns.
- **Mess, drawn crisply.** Splashes, drips and loose brushwork are welcome when they're expressive. Build them like real paint:
  - a hard-edged body with spikes thrown outward along the direction of the hit;
  - satellite droplets that get smaller and sparser with distance;
  - runs that drip down with gravity and end in a bead;
  - a sharp highlight and a thin dark rim where the paint is thick;
  - never blur.
- **Many colours with a system.** On a calm ground (near-black or paper), with neutral text and one light, a whole spectrum reads as rich rather than noisy. Let colour live on the things that are coloured in the world.
- **Ornament with purpose.** Rules, borders and patterns that echo the world's material.
- **Consistency.** Keep strokes, corner radii and corner styles consistent. Align hairlines to the pixel grid.
- **Icons are drawn as part of the world.** Never emoji, and never an icon font pasted in.
- **Type.**
  - Use a display face with character, a calm text face, and tabular figures for numbers.
  - When people choose looks, offer both a playful and a serious type set.
- **Motion.** 150 to 300 ms, eased and physically plausible, showing where things went. Respect reduced motion.

## The cheap tells

A screenshot fails if it has any of these:

- glowing halos or auras behind things;
- soft, blurry blobs, or flat splotches standing in for paint;
- radial gradients used as decoration rather than as light;
- emoji or emoji-style art;
- default form controls in costume;
- boxes inside boxes, or a different corner radius on every element;
- text over busy texture, or grey text too faint to read;
- colours fighting with no system (many colours are fine on a calm ground with neutral text);
- overcorrection: a polished redesign that drained the colour, energy or personality the person liked;
- a tiny hero or a cluttered top;
- misaligned baselines, uneven spacing, or cramped touch targets.

## Looks (themes)

When people can choose a look, each look is a complete world, defined as tokens:

- palette;
- materials;
- a version of the hero;
- ornament;
- type set;
- motion.

Check every screen and state in every look, in light and dark, and measure the contrast. Offer a quiet, minimal look too, such as a simple ring or bar, for people who want less.

## Explanations

- A one-line caption where a section starts, in the world's own voice.
- A first-use hint pinned to the thing it explains, gone for good once it's used.
- Help on the back of the object (flip it over), rather than a separate manual.
- Empty states that teach the first action.

## The screenshot critique loop

1. **Shoot.** Render every screen and key state at 390 x 844 with touch emulation, and at desktop width. Do this in light and dark, and in each look.
2. **Zoom in** on the hero and on the busiest part.
3. **Ask:**
   - Would I ship this to people?
   - What is each part for?
   - Which cheap tells are here?
   - Where would a thumb struggle?
   - Next to the version they liked: is everything on the keep list still here? Did colour, energy or personality drop?
4. **Fix the worst three.** Write down the three worst problems, fix them, and shoot again.

Repeat at least twice for Full work, and once or twice for a feature. A fix needs one look at whatever visibly changed, checked against the style around it.
