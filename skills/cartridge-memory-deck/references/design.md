# Component design notes

## Interaction contract
Keep the collector deck as native horizontal overflow with scroll snap inside a recessed warm sandstone-travertine museum display rail. The pressed cartridge is the active chapter, illuminates its top hardware LED notch, elevates with a deepened floor shadow, and updates a single polite chapter plaque containing its year (`tabular-nums`), heading, story, and discovery pips. Left/right wrap; Home/End select the edges. The draw action prefers unseen chapters, then excludes the currently active one. The discovery Set lasts for the current page visit only.

## Adapting content & tokens
Core tokens: `--bg: #f4f1e9`, `--ink: #24211c`, `--muted: #524c42`, `--accent: #b34d31`. Edit both the four cartridge labels and the `data` array in the template together. Story text is assigned with `textContent`. Keep visible focus rings on the angled cartridges and scroll only the deck rather than the entire document when selecting a chapter.

## Hardware construction
Each cartridge combines an anodized/matte tactile plastic shell (Sand-Ivory, Sage-Olive, Terracotta-Clay, Slate-Cobalt), precision molded upper grip ridges, exposed gold-plated PCB edge contacts, an active accent LED indicator, and a recessed paper label hosting a custom art-directed inline SVG cover illustration. Moderate 3D rotation preserves legibility; the selected cartridge lifts smoothly without shifting document flow. Reduced motion disables transitions and smooth scrolling.
