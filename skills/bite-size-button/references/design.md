# Component design notes

## Visual direction and material craft
Designed as an artisanal Tokyo patisserie showcase on warm bakery linen (`--bg: #f4f1e9`, fine crosshatch weave, sunlit counter radial falloff). The cookie rests on a glazed stoneware porcelain plate with a double gilt-hairline rim and soft ambient foot shadow. The cookie itself combines a multi-stop toasted golden-brown sablé crust (`#dea15d` → `#9e5e29`), a glossy flavor ganache glaze (`--icing`, `--icing-hi`, `--icing-edge`), specular top icing reflection, piped dotted `--accent` frame, and flavor-matched vanilla bean / berry / matcha micro-speckles. An SVG `feDropShadow` wraps the masked cookie group so the real-time drop shadow hugs every freshly bitten scallop edge.

## State and feedback
A round contains six deliberate clicks. Overlapping scalloped circles added to `#holes` inside `#cookie-mask` remove real areas from the cookie; the final click removes the remaining cookie, increments the round counter, reveals `One more?`, and changes `#bite` to a bake-again action. Explicit reset or flavor change clears bites, resets the mask and crumbs, and keeps the count of completed cookies.

## Adapting the interaction
Change `positions` to alter bite locations; keep the six progress pips and six-bite logic aligned if changing the count. The SVG is decorative (`aria-hidden="true"`) while the outer native `#bite` button owns keyboard focus and dynamic accessible name (`Take a bite` → `Bake another cookie`). Flavor pills update `--icing`, `--icing-hi`, `--icing-edge`, and `--speck` together with `aria-pressed`.

## Motion and offline behavior
Each bite triggers a brief spring nibble recoil and scatters irregular rotated crust + glaze crumbs that self-remove after 820 ms. Under `prefers-reduced-motion: reduce`, recoil and crumbs are suppressed while six-bite masking and state updates remain fully functional. Zero external fonts, images, or network requests are used.
