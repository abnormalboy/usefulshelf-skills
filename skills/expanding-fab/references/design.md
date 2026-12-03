# Design and behavior

A cool studio porcelain backdrop (`--bg: #e9ecee`) with soft radial studio lighting frames an editorial intro alongside a machined titanium smartphone chassis (outer chamfered titanium bezel, concentric screen radius, Dynamic Island pill, and hardware side keys). Inside the wallet screen, a satin-white hero wealth card displays tabular balance typography, a positive weekly growth pill, and a luminous emerald area-gradient sparkline chart, followed by three jewel-toned dimensional SVG coin medallions (Bitcoin amber-gold, Ethereum indigo-sapphire, USD Coin cobalt-cyan). The 54 px sculptural `--accent` floating trigger sits with generous clearance above the frosted bottom dock and fans out three glossy floating pill actions over a blurred scrim while rotating into a close glyph.

## Interaction contract

- Clicking the trigger opens the menu and focuses its first action. Escape, the backdrop, or the trigger closes it and restores focus.
- Arrow keys cycle menu items; Home and End jump to the first and last. Tab loops through the three actions and trigger while expanded.
- Hidden actions use `inert`, so they cannot receive keyboard focus.
- Receive opens a sample address dialog with clipboard support and a visible fallback. Send and exchange open amount forms with native minimum, maximum, and step validation (`16px` mobile-safe inputs). Completion announces a preview; no transaction is sent.
- Native dialogs provide modal focus management and Escape support. Closing returns focus to the trigger.
- Reduced motion removes transitions. The layout stacks cleanly on mobile viewports (`390px`) with zero horizontal overflow.

## Customization

Colors accept only hexadecimal CSS values. Text is escaped in HTML and serialized safely in inline JavaScript. Configuration rejects unknown keys, empty labels, and invalid counts.

The template is standalone HTML/CSS/JavaScript with system fonts and inline SVG. CSS easing approximates a spring reveal; there is no physics engine. The sample wallet, address, balances, and exchange behavior are UI demonstrations. Clipboard availability depends on browser permissions and secure context; when unavailable the address stays visible in the notification.
