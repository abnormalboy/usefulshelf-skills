# Interaction and rendering notes

The editable poster is drawn into an offscreen canvas, then sampled from actual alpha-covered glyph pixels. Never replace this with rectangular bounding-box particles: the original shape must still read while it begins falling. Fit text to the available area and support both CJK and Latin text. Side wind affects horizontal displacement while quadratic gravity drives the vertical path. Scatter and gather share the same particles, so an interrupted transition can reverse from its current amount. The animation lasts 1.5 seconds and stops. Reduced motion commits a fully readable or empty endpoint. Keep editable copy as plain input/textContent, never HTML. Limit editable poster text to 36 characters while allowing the independent page heading to remain fully readable up to 300 characters. Canvas Enter/Space toggles scatter/gather; dedicated buttons make the action discoverable.

## Visual tokens and layout

Pair a deep architectural gallery shell (`#0f110e`) and matte control deck (`#161914`) with a museum-framed obsidian poster stock (`#060705`) featuring micro-dot registration grain, hairline exhibition borders, and a high-contrast luminous accent (`#e9ff68` default) driving the top accent rule, editable ink, primary CTA, and luminous kinetic typography. Maintain two balanced columns (`0.92fr / 1.08fr`) above 820px and stack cleanly on mobile with zero horizontal overflow. Keep the poster aspect ratio close to `0.85` and sample canvas dimensions at up to `2x` devicePixelRatio via ResizeObserver so both CJK and Latin strokes stay razor-sharp on retina screens.

## State machine, accessibility, and lifecycle

Track explicit transition state (`set`, `falling`, `fallen`, `gathering`) with a single `requestAnimationFrame` handle cancelled on resample, language change, `visibilitychange`, or reduced-motion toggle. Announce state transitions in one polite live region (`#status`) and update the particle readout (`#particleCount`) after every build. Default poster text localizes to Chinese (`让声音被看见`) in Chinese mode unless the user supplies a custom `phrase` via CLI/params or edits `#words`.

## Parameters and boundaries

Accept `--title` (1–300 chars), `--accent` (3- or 6-digit hex), `--density` (integer 3–8 controlling sampling stride), `--phrase` (1–36 chars), `--lang` (`en` or `zh`), and `-p`/`--params` JSON files. Escape all HTML and inline JSON (`<`, `>`, `&`), never pass user text into `innerHTML`, and keep rendering 100% offline with zero network calls.
