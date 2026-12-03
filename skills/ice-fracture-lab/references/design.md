# Interaction and rendering notes

The crystal is an eight-sided silhouette partitioned into 24 non-overlapping triangles suspended inside a glacial midnight optical chamber (`#050a10`). Each facet receives directional specular shading, clipped internal caustic sheen, and razor-sharp rim strokes; glittering shard motes and an expanding shockwave ring accentuate impacts. Fracture interpolates radial displacement and rotation; refreeze returns those exact vertices to their original positions. Keep the integrity meter and 12-segment cryo bar tied to the target fracture amount, not an unrelated decorative number. An impact changes the seeded directions, including when fully fractured. The 850 ms requestAnimationFrame sequence stops at its endpoint. Reduced motion commits the endpoint immediately. The canvas has Enter/Space equivalents, and all state controls remain ordinary HTML buttons and a range input. A ResizeObserver rebuilds only canvas pixel dimensions, preserving the crystal state. The narrow layout stacks text, crystal, and controls.

## Visual tokens

- Glacial midnight backdrop: `#050a10` (`--bg`)
- Cryo glass telemetry deck: `rgba(11, 22, 34, 0.82)` (`--deck`)
- Primary text: `#eff8fc` (`--ink`)
- Secondary text: `#9eb9c9` (`--muted`)
- Default accent: `#a5e6ff` (`--accent`)
