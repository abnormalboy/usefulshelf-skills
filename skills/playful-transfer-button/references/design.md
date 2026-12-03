# Perimeter light and truthful progress

Styled as a precision-machined Teenage Engineering / Dieter Rams anodized dark hardware studio (`--bg: #14161b`, chassis `#1b1e25`, recessed instrument bays `#111318`, corner fasteners, calibrated millimeter index scale, and glowing LED status indicators). The main actuator `#transfer` is a sculpted beveled mechanical push-button with physical press travel; a normalized rounded SVG path (`pathLength="100"`) carries a short traveling `--accent` LED highlight while work is active and closes its perimeter with a checkmark on completion. Reduced-motion preferences stop the traveling highlight without changing processing.

The right OLED telemetry bay pairs a recessed segmented luminous LED progress meter (`role="progressbar"`) with tabular byte readouts, tactile hardware keycaps, and a live CRC32 checksum receipt bay. The state model is `ready → reading → complete`, with cancellation and read errors returning to a repeatable state. Never set progress from a timer: each percentage reflects a completed 49,152-byte chunk (divisible by three, so concatenated Base64 chunks decode accurately). CRC32 is a file-integrity checksum, not a cryptographic signature.

Cancellation invalidates an operation token checked after every awaited read and animation frame so a cancelled run cannot replace a newer result. Object URLs are revoked on reset. Empty files complete with CRC32 `00000000`. Cap file size (`max_mb`, 1–64) before reading to bound memory use. No upload endpoint is involved.

Keep the native file picker, focus outlines, byte progress bar, and status region when embedding. In a sandboxed iframe, downloads require `allow-downloads`.
