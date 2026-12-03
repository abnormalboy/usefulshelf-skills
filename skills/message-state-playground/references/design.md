# Inspectable message states

Designed as a crisp Swiss precision communication lab (`--bg: #edf1f4` with architectural micro-grid, elevated studio control panel, and dark-glass monospace event trace terminal) paired with an elevated satin-bezel mobile chat device card. State is explicit in a sculpted 5-state pill stepper with luminous status dots: `idle`, `composing`, `sending`, `delivered` (emerald), or `failed` (crimson). Delivery is a local simulation with configurable latency; there is no server, real recipient, or account connection.

One outgoing message can be pending at a time. Capture its content before transmission and preserve its identity on failure and retry. A fail-once scenario resets the next scenario to success, while offline remains offline until changed. During sending, the draft and scenario cannot change and the outgoing bubble displays a smooth shimmer sweep; after failure the scenario can change while the original draft stays protected until retry or reset. A generation token invalidates stale completion callbacks after reset, and reset clears the timer. Repeated retries update the same bubble rather than duplicating it.

Rich examples have real local behavior: sunset landscape postcards can be saved and unsaved in the current session; the audio memo is an explicitly labeled, synthesized three-note PCM WAV with native playback controls; a selected local file becomes a downloadable object URL preserving its bytes (capped at 10 MB). Reset revokes all attachment and audio URLs. User text and file names enter the DOM through `textContent`, never HTML markup.

The feed scrolls independently inside the phone (`overscroll-behavior: contain`). All labels, counters, badges, and buttons maintain WCAG AA >= 4.5:1 contrast. Reduced motion disables bubble arrival and pending shimmer animations.

## Localized regions

Both major regions carry localized accessible names (`Message state controls` / `Local chat preview` in English, and their Chinese counterparts in Chinese). Language changes do not alter message identity, retry behavior, or audio/attachment processing.
