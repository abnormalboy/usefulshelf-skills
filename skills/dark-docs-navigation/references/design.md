# Design and interaction reference

The shell uses a layered obsidian carbon palette (`#090b10` base, `#151a24` active surface, `#10151f` hover), frosted glass sticky header with a sculpted emerald prism emblem, luminous active left-rail bar on the selected row, subtle `← →` keyboard hints, and structured callout + code snippet + quick-jump prose cards. Header tabs use a glowing 2px accent underline; generic inline line icons require no icon font.

## Layout

The body is a flex column. The sticky frosted-glass header wraps cleanly on narrow screens; below it, a fixed-width sidebar sits beside a flexible article panel. At 720px and below, navigation collapses behind an accessible drawer toggle with `overscroll-behavior: contain`; the sidebar has a 58vh maximum height and scrolls independently. Keep `min-width: 0` on the article panel so long text can wrap.

| Token | Default | Purpose |
| --- | --- | --- |
| `--bg` | `#090b10` | Page background |
| `--surface` | `#151a24` | Selected row & cards |
| `--hover` | `#10151f` | Hover feedback |
| `--text` | `#f3f5fa` | Main text |
| `--muted` | `#98a3b8` | Secondary text |
| `--section` | `#7c88a1` | Group labels |
| `--accent` | `#10b981` | Active rail, tab underline & focus ring |
| `--border` | `#1d2432` | Dividers |
| `--tree` | `#334056` | Dashed hierarchy connectors |
| `--sidebar-w` | `280px` | Desktop navigation width |
| `--radius` | `8px` | Row corners |
| `--row-h` | `36px` | Top-level row height |
| `--duration` | `220ms` | Transition duration |

## State

`aria-current="page"` identifies one selected row. Parent buttons use `aria-expanded` and `aria-controls`; opening removes `inert` from the associated submenu. Closing restores `inert` and hides the children. Dashed borders on pseudo-elements provide the vertical and horizontal tree lines.

Top tabs use roving tabindex, Left/Right and Home/End keys, `aria-selected`, and a labelled panel. Selecting a sidebar row returns the header to Documentation. Both expandable groups open automatically for an initially selected child.

The expand transition uses a fixed 420px maximum height. If adding enough children to exceed that height, update the limit or measure the content height. Reduced-motion preferences disable transitions. Avoid encoding easing functions in variables used by CSS duration arithmetic.

## Integration boundaries

Replace sample article text before using this in a live product. For real page navigation, use appropriate links and route state. Do not claim that the sample tabs provide search or query execution. Preserve visible keyboard focus, prevent collapsed controls from receiving focus, and verify customized colors for readable contrast.
