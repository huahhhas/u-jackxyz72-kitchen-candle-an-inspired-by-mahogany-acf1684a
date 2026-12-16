#!/usr/bin/env python3
"""Write an original inspired-by Mahogany Teakwood kitchen candle recipe."""

import os

ENTRY = """Mahogany Teakwood — Inspired-By Kitchen Candle
An original blend from the public notes, not the proprietary formula. Makes one 240 ml jar, 75 mm across.

Weigh 190 g soy-coconut container wax and 17 g fragrance total (9% of wax): 6 g mahogany, 5 g black teakwood, 4 g dark oak, 2 g frosted lavender candle oils. Fit one CD-10 cotton wick. Woods lead warm and dry; lavender is just a cool lift, never soapy.

1. Stick the wick dead-centre in a clean, warm jar; hold it straight with a wick bar.
2. Melt wax in a jug in simmering water to 75°C — never over direct heat.
3. Off the heat, cool to 65°C, add all 17 g fragrance, stir slowly 2 minutes.
4. At 57°C pour slowly down the side, leaving 10 mm headspace; recentre the wick while liquid.
5. Cool undisturbed 24 hours, lid, cure 10 days, then trim wick to 5 mm.

Safety: burn on a heatproof surface away from drafts and flammables, never unattended, under 4 hours at a time, and stop when 10 mm of wax remains.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
