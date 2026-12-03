# Parallax Laser Card Design Reference

## Core Tokens & Surface

- Base card body: layered deep obsidian radial gradient (`#1d2c4d` -> `#0d1426` -> `#060a14`) with machined bezel border (`rgba(164, 198, 255, 0.34)`) and `24px` corner radius.
- Foil sheen & Fresnel edge: radial diffraction light at `(--mx, --my)`, dynamic diagonal specular sweep (`--glint`), fine `118deg` micro-stripes, and crisp inner Fresnel edge highlight.
- Micro-engraved layer: inline SVG corner fiducials, precision calibration ticks, and subtle dashed reticle at `translateZ(3px)`.
- Typography: high-contrast foreground `#ffffff` (`>= 16:1` over obsidian) with edition pill (`NO. 01`), circular arrow badge, and secondary labels `#cddbf0` (`>= 10:1`), offset forward at `translateZ(calc(var(--depth) + 10px))`.
- Contour spectrum: per-ring phase-shifted `conic-gradient(from calc(var(--hue) + var(--i) * 14deg), #8efdf0, #6ab5ff, #c6a3ff, #ff8ec7, #ffe59c, #8efdf0)`.

## 3D Layer Geometry

- Outer stationary stage: `perspective: 1100px`, `touch-action: pan-y`.
- Card dimensions: `width: min(100%, 330px)` (`280px` below `600px`), `aspect-ratio: 0.79`, `transform-style: preserve-3d`.
- 12 contour rings (`i = 0..11`): inset `6*i px` vertical / `4*i px` horizontal, organic radius `43% 57% 60% 40% / 44% 34% 66% 56%`, transformed by `translateZ(depth * i / 11) rotate(i * -7deg)`.
- Keep `overflow: hidden`, `opacity < 1`, and `filter` off preserve-3D ancestors so layers never flatten.

## Motion & Accessibility

- Compute normalized pointer offset `x, y ∈ [-1, 1]` against the stationary `.laser-stage` bounding rect.
- Interpolate `current += (target - current) * 0.12` inside `requestAnimationFrame`; stop automatically when settled, off-screen (`IntersectionObserver`), hidden (`visibilitychange`), or unmounted.
- Respect `prefers-reduced-motion: reduce`: freeze tilt and auto-rotate while keeping static layered contours and glow sliders functional.
- Expose customizable copy props (`brand`, `titlePrefix`, `titleStrong`, `caption`, `lang`) so callers replace demo text with their own brand.
