# Like-feedback component model

Four explicit contexts illustrate tutorial content, portfolio work, product updates, and community discussion. The UI cards have no fabricated histories, timestamps, or user activity. Each includes a bespoke SVG scene glyph, an identifiable like button, and its local count.

## Visual craft and surfaces

Built as a high-craft obsidian creator studio (`--bg: #0d0f14`, elevated dark glass cards `#141821` → `#1a1f2b`, subtle architectural dot matrix, razor-thin specular top rims) so the luminous ruby-coral `--accent` (`#ff527b`) heart reactions carry clear focal energy. Liked cards illuminate with a subtle accent perimeter tint while keeping >= 4.5:1 AA contrast across every label, counter, and filter control.

## User state

Four boolean likes are the source of truth. Each card count is one when selected and zero otherwise; the total is their sum. Filters only change visibility. A toggle updates pressed state, the action label, card count, total, reset availability, and status text.

Reset clears all booleans and restores the All filter. If a toggle hides the focused card, move focus to the next visible card or active filter. Filled hearts, glowing radial ring + 10-particle burst, button text, counts, and pressed state together express selection; color is not the only cue.

## Separate demonstration state

The preview heart sits inside an elevated obsidian telemetry console with no connection to the likes array. One cancellable timer advances its press, fill/particle, and completion phases. A run identifier invalidates stale callbacks. Stop, page visibility, and motion-preference changes cancel pending work. There is no initial autoplay and no repeating loop.

The historical stagger argument controls delay between preview phases. It does not change user cards. Reduced motion removes scale, ring, and particle animation while keeping all semantic actions usable.

## Language and boundaries

A Chinese and English dictionary supplies visible text and accessible labels. Runtime language follows `?lang=zh` or `?lang=en`. Explicit text overrides are never translated or inserted as HTML. Query parameters cannot inject arbitrary content.

This demo is offline and ephemeral. Replace local state with application-owned state only during integration. Real backend use needs its own requests, error handling, optimistic-update rollback, and persistence; this template does not implement or claim them.
