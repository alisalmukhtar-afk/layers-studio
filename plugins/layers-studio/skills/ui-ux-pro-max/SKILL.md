---
name: "ui-ux-pro-max"
description: "UI/UX rulebook for designing, building, or reviewing interfaces: pages, app screens, components, design systems. Use when how something looks, feels, or is interacted with matters."
---

*Chat edition of UI UX Pro Max (nextlevelbuilder/ui-ux-pro-max-skill, MIT). The full version with its searchable style/palette/font database lives in Claude Code.*

Use this when the task changes how something **looks, feels, moves, or is interacted with**: new pages or screens, components, design systems, color/type/spacing choices, or reviewing UI quality. Skip it for backend logic, data work, and non-visual scripts.

## Step 1: Set a design system before building

For any new page, app, or visual direction, decide these first and state them in one short block:

1. **Product type and audience** (e.g. booking app for a salon, fitness tracker for beginners, SaaS dashboard for clinicians).
2. **Style**: one named style that fits the product (e.g. minimal/Swiss, soft UI, glassmorphism, brutalist, editorial, bento grid). Never mix flat and skeuomorphic at random.
3. **Palette**: primary, secondary, accent, neutral scale, and semantic colors (success/warning/error), as tokens. Pick colors for the product's mood, not by default (no reflexive purple gradients on white).
4. **Type pairing**: one heading font + one body font, with a scale (e.g. 12/14/16/20/24/32/48). Body text 16px, line-height 1.5.
5. **Spacing and shape**: a 4/8px rhythm, one corner-radius scale, one elevation scale.
6. **Icon family**: one SVG set (e.g. Lucide, Phosphor), one stroke weight, one style per hierarchy level.

Then build only with those tokens.

## Step 2: Apply rules by priority

| # | Category | Must have | Avoid |
|---|---|---|---|
| 1 | Accessibility (critical) | Text contrast 4.5:1, alt text, keyboard nav, labelled controls, visible focus | Removing focus rings, icon-only buttons without labels, color as the only signal |
| 2 | Touch & interaction (critical) | Targets 44×44px+, 8px+ between targets, pressed/loading feedback within ~100ms | Hover-only actions, instant 0ms state jumps |
| 3 | Performance (high) | WebP/AVIF, lazy loading, reserved space for media (CLS < 0.1) | Layout shift, layout thrashing |
| 4 | Style selection (high) | Style matches product type, consistent throughout, SVG icons | Emoji as icons, mixed styles |
| 5 | Layout & responsive (high) | Mobile-first breakpoints, no horizontal scroll, readable line length | Fixed-px containers, disabled zoom |
| 6 | Typography & color (medium) | Semantic tokens, 16px base, clear hierarchy | Body text < 12px, gray-on-gray, raw hex in components |
| 7 | Animation (medium) | Motion that conveys meaning, timing by distance/context, reduced-motion support | One duration for everything, animating width/height |
| 8 | Forms & feedback (medium) | Visible labels, errors next to the field, helper text, progressive disclosure | Placeholder-only labels, errors only at the top |
| 9 | Navigation (high) | Predictable back, bottom nav ≤ 5 items, deep links | Overloaded nav, broken back |
| 10 | Charts & data | Legends, tooltips, accessible colors | Meaning carried by color alone |

Every screen also needs its **empty, loading, and error states** designed, not just the happy path.

## Step 3: Pre-delivery checklist

Before handing over any UI, check:

- **Visual**: no emoji as icons; one icon family and style; tokens used everywhere (no ad-hoc colors); pressed states don't shift layout.
- **Interaction**: every tappable thing gives feedback; targets ≥ 44px; disabled states look and act disabled; no conflicting gestures.
- **Light/dark**: text ≥ 4.5:1 in both themes; dividers and states visible in both; each theme checked separately.
- **Layout**: works at 375px and on large screens; content not hidden behind sticky bars or safe areas; 4/8px rhythm holds; long text has a readable measure.
- **Accessibility**: decorative icons hidden from screen readers; meaningful icons and images labelled; form errors inline and announced; reduced motion and large text don't break layout; drag/swipe actions have button alternatives.

When reviewing someone's UI, report findings in this priority order, most severe first, with the specific fix for each.