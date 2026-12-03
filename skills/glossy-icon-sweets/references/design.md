# Component design notes

## Jelly-glass optical rendering
The six original `200 × 216` SVG candy-glass icons sit on a pearl-silk studio canvas (`--bg: #f3f0e9`, `--ink: #261e33`, `--muted: #504561`, `--accent: #6f4b99`). Each icon layers a tinted caustic ground bounce shadow, soft contact shadow, colored translucent spherical body, upper-left volume highlight, bottom subsurface refraction glow, crisp gradient specular rim, dimensional multi-detail enamel/glass symbol, and curved Apple Aqua dome sheen controlled live by the gloss slider. Every thumbnail and the inspector preview use a unique gradient/filter prefix to prevent SVG ID collisions.

## Frosted inspector & per-icon edits
The right-hand frosted glass studio inspector displays a spotlight pedestal preview alongside native color swatch, gloss (`0–100%`) and tilt (`-20°` to `20°`) controls with `tabular-nums` badges. Each icon stores its own color, gloss and tilt independently; selecting an icon restores its own values, and Reset affects only that icon.

## Export and accessibility
Download generates a self-contained offline SVG of the selected icon preserving its edited color, gloss optics and tilt transform, then revokes the Blob URL. All buttons, labels and status messages satisfy WCAG AA contrast (`>= 4.5:1`), hover elevation is gated behind `@media (hover: hover)`, and reduced motion disables transitions.
