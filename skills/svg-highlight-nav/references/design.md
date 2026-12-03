# Design and behavior

A tactile Swiss-Japanese warm cotton paper page (`#f6f3eb`) with subtle inline SVG grain, double-rule architectural masthead, wide editorial navigation, and elevated folio showcase panel frame the calligraphic ochre-gold highlight loop (`#dca822`). Each tab renders a double-stroke inline SVG loop — a translucent highlighter wash under-stroke paired with a crisp tapered pen loop — with staggered draw-in animation. Each ring belongs to its button, so wrapping and resizing require no global coordinate measurements.

## Interaction contract

- Hover animates the ring around a candidate without replacing the selected content. Leaving returns to the focused or selected tab.
- Clicking selects a tab and updates its heading, paragraph, counter, `aria-selected`, and tab panel label.
- Arrow keys, Home, and End are handled inside the tab list only, moving focus and selection. One selected tab remains in the normal tab sequence.
- Pending Web Animations are cancelled when another highlight starts. This prevents delayed animation completion from restoring a stale selection.
- The reduced-motion preference is monitored live; the final ring remains visible without drawing motion.

## Adaptation

`items` supplies content directly; each object must have only `label`, `heading`, and `body`. The generator validates lengths and count, rejects unknown configuration, escapes text, and protects inline JSON against closing-script injection. Colors are hex-only.

Ring paths are locally drawn vectors, rendered with a non-scaling stroke. The animation is a stroke reveal, not physical ink simulation. All assets are inline and the output works offline. The bundled content represents section tabs rather than multiple network-loaded pages.
