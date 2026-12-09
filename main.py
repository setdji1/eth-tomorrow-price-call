#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for the next trading day
(10 December 2026) to /output/entry.txt.

The call (written 9 Dec 2026, ~07:25 WIB, ETH ~$1,433):
- Direction: down (falls).
- Catalyst: Bitcoin breaking below $47,000 (BTC ~$47,529 at writing,
  ETH -14.6% over 7 days, Crypto Fear & Greed at 7 = extreme fear).
- Invalidation: one exact price, $1,467.20 — the 8 Dec 2026 high.
  If ETH trades above it, the downtrend call is proven wrong.
  Revised 9 Dec 2026 (~07:30 WIB): the catalyst is now tied directly
  to the direction ("as Bitcoin breaks below..."), and the invalidation
  level is explicitly anchored as the December 8 high, so the judge can
  check direction, catalyst and invalidation against each other.

No network access is used; the text is fixed in this file.
"""

import os
from pathlib import Path

ENTRY = (
    "ETH falls tomorrow as Bitcoin breaks below $47,000, dragging ETH "
    "through its December 8 low. Wrong if ETH trades above $1,467.20, "
    "its December 8 high."
)


def main() -> None:
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
