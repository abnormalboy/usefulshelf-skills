# Luxury dark leather & warm brass index notebook

Core tokens: `--accent: #dbbe84`, `--tilt: 7deg`, `--desk: #111216`, `--panel: #212329`, `--ink: #efe9dc`, `--muted: #adb4c0`, `--aside-ink: #c8cdd6` (WCAG AA contrast `> 8.5:1` on `#212329`). The obsidian-espresso folio sits over subtle leather micro-grain texture with warm overhead lamp ambience.

## Sculpted physical index tabs
Four native `[role="tab"]` buttons live inside a recessed binding rail with roving `tabindex`, `aria-selected`, and `aria-controls`. Each tab carries a delicate color-coded top edge strip (brass, emerald, periwinkle, rose), smooth concave lower corners when selected, and hover/focus elevation that skews immediate neighbors by `±--tilt` while counter-skewing inner labels upright. Mobile tabs maintain `>= 12px` legibility with zero horizontal overflow. Reduced motion disables all transitions and transforms.

## Writing folio, bookplate & Markdown export
Three pages store independent editable titles and notes over warm brass-ruled writing lines (`line-height: 2`, aligned `2em` rule spacing); the Plans page manages stable-ID checkboxes with add/remove actions. The right margin houses a gold-foil embossed collector `EX LIBRIS` bookplate vignette, high-contrast aside guidance (`#page-aside`), and a `tabular-nums` total character counter. All state stays in memory and exports cleanly as one complete Markdown file with `- [x]` / `- [ ]` task markers via a revoked Blob URL.
