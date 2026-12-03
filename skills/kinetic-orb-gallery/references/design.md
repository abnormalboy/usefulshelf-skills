# Composition and interaction

Canvas is a decorative view of an accessible object selection interface. Swatches and arrow buttons expose every item without requiring precise dragging. Horizontal gestures rotate; vertical touch gestures remain available for page scrolling. The spread slider changes the ellipse radii. The display uses Canvas 2D, not WebGL. Textures are eight distinct original Bauhaus/Constructivist geometric medallions drawn procedurally, not photographs.

## Visual system

Warm architectural travertine linen (`#f1ede4`), elevated museum plinth surfaces (`#faf7f0`), hairline architectural orbit tracks and crosshairs, editorial typography, and eight richly patterned ceramic-glazed discs with rim highlights and depth-proportional drop shadows establish gallery-grade hierarchy. No external assets are requested. Preserve generous central whitespace and clear separation between controls and art.

## Motion lifecycle

Automatic animation uses a single requestAnimationFrame loop with bounded frame delta. Pause, document visibility, system reduced-motion changes, and interaction update that loop. Reduced motion stops automatic rotation but explicit controls remain functional. Avoid adding continuous shader-style effects or a second animation loop.

## Content boundaries

The default artwork is abstract geometry. Detail and object text are sample content. This template has no contact submission, analytics, external navigation, image loader, or backend. Replace sample data before using it as a real portfolio.
