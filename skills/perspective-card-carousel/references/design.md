# Perspective composition

Seven collector-edition cards are drawn in an isolated 3D perspective gallery stage (`#101311`). Each card has a native button wrapper, a multi-layered art-directed inline SVG poster with diagonal glass sheen and specular edge rim lighting, and a frosted dark glass caption strip for guaranteed legibility. The center card is largest and illuminated by an overhead gallery spotlight and a dynamic color-matched ambient floor glow (`--stage-glow`); adjacent cards turn smoothly into the arc and recede. Tactile hardware pill controls and an expanding pill-dot indicator sit cleanly below the stage.

## Geometry

For relative offset d, the card angle is d multiplied by a responsive gap. Its x position is sin(angle) times the radius; z is (cos(angle) - 1) times the radius. Rotation around Y faces the card into the arc. Visibility and brightness decrease away from the center. Hidden cards are inert and removed from the accessibility tree; the active card is keyboard focusable. Slide selectors remain available for every item.

## Lifecycle

Selection interrupts the previous requestAnimationFrame transition. Position interpolates to the shortest wrapped destination with an ease-out curve, then normalizes to an integer. Pointer capture keeps horizontal dragging consistent outside the stage, and cancellation restores a stable selected state. Autoplay uses a single timeout restarted after each transition, rather than a competing interval.

Reduced motion changes are observed dynamically. Hidden tabs stop autoplay and finish the current selection. Keyboard focus and open dialogs prevent unattended movement. Keep this state centralized when adding controls; multiple independent timers can produce duplicate steps.

## Adapting content

Project names, categories, descriptions, and original SVG art live in the same script. Replace those together. Captions are plain text constants controlled by the template author; do not interpolate untrusted network content as HTML. The Python generator only accepts escaped presentation text, validated color, and bounded speed. No network services or external media are part of the package.
