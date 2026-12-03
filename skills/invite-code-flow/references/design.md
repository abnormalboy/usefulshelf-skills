# Design and behavior

A luxury embossed stationery experience on warm archival cotton paper (`--bg: #f1f3ee` with fine fiber texture and sunlit gallery falloff). A sculpted stationery tray frames an engraved letterpress invitation ticket whose code stays stationary underneath. Clicking the embossed cover sheet or dragging it to the left peels it away from its right edge: a metallic champagne-foil curled underside (`#paperBack`), satin sheen gradient, blind-debossed double frame, foil monogram seal, crease highlight, and moving drop shadow convey real lifted paper. The underlying `.code-text` never shifts or translates.

Once revealed, the magnetic high-contrast `--accent` copy control reports success or selects the code with a manual-copy instruction. Covering the code again restores the embossed sheet and clears feedback. No verification dialog, simulated registration, or automatic invitation exists.

## State and accessibility

The paper control exposes the reveal state through `aria-expanded`. Keep covered actions unavailable to keyboard and pointer input via `inert` and `aria-hidden`. Provide a button-based reveal and re-cover path so dragging is optional. Closing with Escape restores the cover and returns focus. Feedback is announced through a polite live region. Reduced motion removes animated transitions while preserving reveal, copy, and re-cover states; there is no automatic demo timer.

Dragging left advances the same reveal state as clicking. Keep the underlying code geometry stable throughout the gesture, and settle interrupted or completed gestures into a usable covered or revealed state. Re-covering restores both paper position and interaction state so the effect can be repeated.

Each copy attempt receives a sequence number. Re-covering or starting another attempt invalidates older completions. Successful copying leaves feedback visible until another attempt or reset, rather than clearing it before the user can read it.

## Clipboard behavior

In a standalone window, the click handler first starts `navigator.clipboard.writeText(code)`. It also tries `document.execCommand('copy')` synchronously within that same click, before transient user activation is lost. Either a resolved Clipboard API operation or a true legacy return value confirms success. Failure or a two-second timeout selects the visible code and requests manual copying. If selection itself fails, the message tells the user to select or long-press the code.

An iframe prefers an optional parent bridge, because sandbox clipboard permission can differ from the host page. The component remains usable without a bridge: it selects the code for manual copying after a short timeout. It sends:

```js
{ type: 'usefulshelf:copy', requestId: 'unique-per-attempt', text: 'HELLO-GOOD' }
```

The host performs the copy and returns to the requesting iframe:

```js
{ type: 'usefulshelf:copy-result', requestId: 'same-request-id', ok: true }
```

The child accepts only messages from `window.parent` with the pending request ID and a boolean `ok`. A negative result or no response within two seconds selects the code and explains manual copying. It never reports success merely because a message was sent. Late or cancelled results are ignored.

## Integration boundaries

Provide the user's actual authorized invitation code through the host application's own data flow. This generated demo embeds a public sample code and only displays or copies it. Validity, expiration, membership permissions, registration, and message delivery belong to the product's backend and surrounding application.

All assets are inline. Text is escaped, JSON protects script boundaries, CSS colors are hex-only, and unknown configuration keys are rejected. `?lang=zh` and `?lang=en` switch all built-in visible text and accessible labels. Explicitly provided title and subtitle text are preserved.
