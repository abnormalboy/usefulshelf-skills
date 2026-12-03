# Component design notes

## Storybook diorama atmosphere
Framed in a beveled arched gallery shadow-box on warm matboard (`--bg: #f4f1e9`), the scene transitions smoothly between a multi-stop golden-hour sky (`#7aaec4` → `#f0d49c` → `#f6be82`) and a twilight indigo aurora sky (`#0c162b` → `#244064` with soft teal-indigo aurora veil). The architectural storybook cottage features layered plaster shading, a pitched slate-terracotta roof, brick chimney with gentle rising smoke wisps, an arched oak door with brass knob, and a 4-mullion paned window that radiates warm amber light across the night meadow.

## Segmented control
Two native buttons share one sculptural elevated sliding thumb with a crisp 2 px `--accent` rim, subtle `--accent` surface tint, top specular bevel, and luminous `--accent` active icon. `aria-pressed` reflects the current option, while left/right and Home/End switch and focus the chosen side. Keep button widths (`120px`) and the thumb's `124px` offset aligned when resizing.

## Scene behavior
The same `.night` state class crossfades the sky, aurora, hills, cypress trees, sun/crescent moon, chimney smoke, and glowing cottage window. The lunar cutout is completely hidden in daylight. The scene's accessible description follows the selected state. Up to five extra clouds are retained when switching into night and reappear in daylight. Each nighttime wish launches a 1.2 s shooting star and adds a stationary star (capped at 60).

## Motion
Under `prefers-reduced-motion: reduce`, transitions, chimney smoke motion, and shooting-star animations are disabled while stationary wish stars and cloud additions remain fully functional. Zero external images, fonts, or network calls are required.
