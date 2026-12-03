# Interaction and rendering notes

The glass orb is a Canvas2D approximation built from volumetric ambient nebula bloom, clipped additive (`lighter`) procedural ribbons, concentric acoustic calibration rings, Fresnel chromatic rim light, glass specular highlights, and deterministic starlight motes. It is not a physical shader. Idle, listening, and speaking each change the ribbon frequency, amplitude, and reactive equalizer spectrum strip. Manual energy and the explicitly labeled synthetic waveform control the envelope; never imply live microphone activity. The demo runs for at most 12 seconds. A pointer or keyboard pulse runs for 1.8 seconds, then becomes static. Respect reduced motion by rendering only a static state and explaining why the demo does not move. Pause on hidden tabs. Preserve semantic mode buttons, luminous palette orb controls, slider labels, status feedback, and visible focus. The rendering resolution is capped at devicePixelRatio 2.

## Visual tokens

- Cosmic backdrop: `#07060d` (`--bg`)
- Frosted deck surface: `rgba(18, 16, 32, 0.78)` (`--surface`)
- Primary text: `#f5f2ff` (`--ink`)
- Secondary text: `#b6aed0` (`--muted`)
- Default accent: `#bda8ff` (`--accent`)
