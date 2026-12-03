# Renders in artifacts, sites and app UI

## Decide the shot from the layout

Sketch the layout first: where the headline, buttons, cards or widgets sit. Then frame the render so the subject lives in the empty part and the busy part of the picture sits behind nothing important. Lens shift moves the subject without changing perspective. For a dark UI, a night or studio-black scene gives text a calm ground; for a light UI, an overcast or white-cyc studio HDRI.

## Sizes and formats

| Use | Render | Ship |
| --- | --- | --- |
| Full-bleed hero, desktop | 2560x1440 or 2560x1600 | WebP q82 to 88 (150 to 400 KB) plus a 1280 wide version for phones |
| Card or tile image | 2x the CSS size | WebP q85 |
| Object on UI (product, icon-like) | `film_transparent = True`, square, 1024 or 2048 | WebP with alpha, or PNG if alpha must be exact |
| Background loop | 1280x720 frames, 4 to 8 s, seamless | WebM (VP9) under 3 MB, poster frame as WebP; or a still plus the live shader |
| Light and dark themes | Same camera, two HDRIs or two exposures | Swap by `prefers-color-scheme` |

## In a claude.ai artifact

- Upload the WebP as an artifact asset (Artifact publish with `asset: true`) and reference the returned URL; do not base64 large images into the page.
- Put the credit line for CC BY assets in the page footer: "Car model by <author> (CC BY 4.0), HDRI by Poly Haven (CC0)".
- Text over a photo needs contrast: darken the area behind text in post (or with a CSS gradient), never a blurred box. Check 4.5:1 on the actual pixels behind the text.
- Respect `prefers-reduced-motion` for any live layer; the still frame alone should already look finished.

## Ideas that work well

- A product hero: the user's object (or a CC model of a similar one) on a seamless backdrop, one key light, a reflection on a glossy floor.
- A moody app background: a night street or interior, very low exposure, the subject placed where the UI is sparse.
- Realistic "icon" objects: a single model rendered on transparent background at a 3/4 angle with a soft studio light, used at 128 to 256 px.
- Turntables for a portfolio or product page: 24 to 48 frames around the subject, played as a scrubbable sprite or a short video.

Not for: diagrams, charts, flat icons, pixel art or illustrations meant to look drawn. Those stay SVG or canvas, as the layers skill says.
