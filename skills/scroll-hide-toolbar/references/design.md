# Scroll-aware toolbar design

## Structure

A responsive device stage contains a separately scrollable two-column grid. A short pill with three view buttons sits on the left; a separate circular plus button sits on the right with a wide gap between them. On screens up to 480px wide, the stage fills the viewport using dynamic viewport height. Safe-area insets lift the controls above device edges.

The demo uses generic inline SVG icons with CSS backgrounds. It contains no external image or font assets. The view buttons update their own selection only; the plus button adds a sample tile and scrolls it into view.

## Scroll algorithm

A passive scroll listener schedules one requestAnimationFrame callback. Each callback clamps the current scroll position to the container's valid range, updates the previous position, and accumulates travel in the current direction. A reversal resets that accumulation, preventing a previous direction's partial delta from triggering the opposite action.

After travel reaches `hideThreshold`, downward motion contracts the pill to the profile circle and fades the plus button. Upward motion restores both controls. Within 24px of the top they remain expanded. The listener never changes scroll position, so it does not create a feedback loop.

The profile circle remains interactive while the contracted pill's other buttons and the plus button become inert. Keyboard focus on those controls keeps the pill expanded. Left/Right and Home/End move among view buttons, using a single tab stop. The plus button scrolls to the added sample tile unless reduced motion is requested.

## Appearance

- Light theme: studio platinum backdrop (`#e2e6ee`), crisp white stage (`#ffffff`), frosted liquid-glass dock (`rgba(255,255,255,0.68)`).
- Dark theme: deep titanium backdrop (`#080a0f`), obsidian OLED stage (`#10131a`), translucent dark liquid glass (`rgba(24,27,36,0.76)`).
- Anodized titanium device bezel wrapper (`.device-chassis`) with subtle side buttons, Dynamic Island with optical camera glint, glossy glass screen sheen, and 12 multi-layered inline SVG app icons — while `.phone` keeps `background-color: var(--stage)` so explicit color overrides remain directly observable.
- Explicit color parameters override the selected theme's defaults.
- The pill uses 26px backdrop blur, a luminous top refraction highlight, subtle cyan underside bounce, and soft layered elevation. Without backdrop-filter support its translucent background remains usable.
- Contracting animates the pill from 160px to 56px over 320ms by default. The plus button fades and shifts down while the profile circle stays fixed.
- Active buttons use the accent color with a lightly tinted ring surface. Focus gets a visible accent outline.

## Integration boundaries

For a full page, replace the demo scroller reference with the project's actual scrolling element and position the toolbar within the appropriate fixed or sticky context. Ensure there is sufficient bottom padding for content behind the toolbar. Keep navigation accessible even when scrolling is unavailable or reduced motion is enabled. Replace the example view selection with links or application state when actual navigation is needed.
