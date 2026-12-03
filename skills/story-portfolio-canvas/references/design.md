# Component design notes

## Image field
A museum-grade dark architectural header (`#131513` obsidian canvas with subtle overhead gallery skylight) frames six sculpted warm-stone and chiaroscuro 3D-lit SVG architectural studies inside dark gallery-framed plates with specular top rims and frosted glass caption strips. The portrait artworks use multi-stop material gradients (travertine, brushed brass, matte stoneware, oak, archival linen), cast shadows, and vignette light to create tactile depth without external images. Keep the serif heading calm relative to the gallery and preserve unique SVG gradient and filter IDs between gallery and detail instances.

## Three layouts and filters
Filters determine visible project IDs. Scatter, Grid and Orbit position the same native buttons. Scatter uses explicit X/Y/Z positions, overlapping cards and restrained rotations. Pointer movement subtly adjusts the field perspective only in Scatter and when reduced motion is off. Orbit projects positions into X/Z space with stronger side turns and angle-based stacking; Previous/Next changes the centered project, and keyboard focus brings that project forward. There is no continuous autoplay. Grid offers a conventional accessible comparison layout. Keep filtered projects hidden from both rendering and keyboard flow.

## Dialog and responsive behavior
Clicking a project opens a native modal dialog named by its heading. Focus goes to Close; Escape and explicit Close return focus to the opener. Changing layouts does not open a story. The live status region announces filter, layout and orbit changes.

On mobile, dedicated scatter positions and smaller portrait cards preserve a layered field; Grid uses two minmax(0,1fr) columns. Orbit crops its decorative periphery within its own stage. Every inline SVG uses height:auto. Reduced motion removes transition interpolation and pointer parallax while retaining direct state changes. The generator background controls the page surface, and accent controls small studio details. All assets are inline and operate without network access.
