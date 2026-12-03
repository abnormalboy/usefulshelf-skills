# Sidebar as a creative vinyl sticker studio

The collapsible sidebar (`224px` expanded / `68px` collapsed) transitions cleanly from an icon rail into labeled collections with elevated floating vector flyout sheets. Selecting a collection updates the active ink and tray stickers without clearing existing canvas stickers.

## Die-cut vinyl stickers & cutting mat
Core tokens: `--accent: #f06c45`, `--ink: #1e2a24`, `--muted: #46554b`, desk `#eceae2`, cutting mat `#cad7c7` → `#bdccb9` with subtle metric grid rules framing the cream micro-dot sticker sheet (`#fffdf7`). Each of the nine illustrated stickers (`smile`, `flower`, `star`, `planet`, `cloud`, `bolt`, `leaf`, `heart`, `spark`) renders with a thick glossy white die-cut kiss-cut border, subtle hairline edge contour, crisp ink details, and a lifted `#vinyl-peel` drop shadow.

## Manipulation & export
Up to twelve stickers each store shape, color, position and rotation. Quick vinyl color swatches supplement the native `#ink` color picker. Arrow keys nudge the focused sticker, Delete removes it, and focus is restored cleanly after re-rendering. Pointer dragging uses SVG coordinate math accounting for `preserveAspectRatio` letterboxing and pointer capture. Exporting clones `#board`, strips `.selection` and editor attributes (`tabindex`, `role`, `aria-*`, `data-id`), and produces a self-contained `1120 × 680` editable SVG.
