# Design and behavior

An artisanal Kyoto specialty coffee journal on a warm ceramic-ivory washi canvas (`--bg: #eee9e2`), pairing an editorial serif headline (measured at `8.2em` in Chinese to guarantee zero single-character orphan wraps) with an elevated porcelain-white journal card (`#fcf9f4`) framed by a soft ceramic rim. The empty state features a hand-crafted SVG pour-over V60 dripper, glass server, and botanical coffee-cherry sprig vignette.

At the base of the card, three 72 px espresso-mahogany (`--accent: #642d2b`) metaballs separate horizontally inside a recessed porcelain dock well. A Gaussian blur plus alpha threshold (`#liquid-filter`) creates silky organic bridges during travel, while sharp transparent native buttons on an upper layer carry crisp top specular highlights and 1.7 px stroke icons.

The side controls are inert and hidden while collapsed. Opening updates `aria-expanded` and makes them operable. Arrow keys, Home, and End open the menu if necessary and move among beans, hub, and cup. Escape closes the menu and focuses the hub. Hover and focus share liquid attraction styling; `prefers-reduced-motion: reduce` removes both transitions and the SVG filter.

## Working demonstration

Beans and cup actions open a native dialog with a required coffee name and optional note (`16px` mobile-safe inputs). Names accept up to 60 characters and notes up to 100; whitespace-only names are rejected. Saved entries replace the empty state as porcelain tasting cards with custom SVG bean/cup medallions. Each entry can be removed, and Clear journal resets the demonstration. Status updates use a polite live region. Entries are rendered with DOM text APIs, never HTML interpolation.

The coffee journal intentionally stores data only in memory. There is no persistence, account, upload, or backend. Refreshing resets the journal. All graphics, fonts, styles, and scripts work without network requests.

## Geometry and limits

Keep hit targets aligned with blob centers when changing `--spread` or `--size`. SVG filter behavior may differ slightly by browser; the functional controls work without the filter. Text and colors are configurable through a validating Python generator; unknown keys and unsafe CSS values are rejected.
