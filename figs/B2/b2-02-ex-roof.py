"""B2, Chapter 2, fig:ebl-ex-roof, the exercises. Two flat roofs in the same sunlight, 800 W/m^2: a white roof of
albedo 0.85 and a black roof of albedo 0.10. The arrows going back up have widths in proportion to the sunlight each
roof sends back, 680 and 80 W/m^2. A drawing; the numbers are those of the problem."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from phb.figlib import figure  # noqa: E402

K = 0.0008                  # width of a band per W/m^2
IN = 800
assert round(0.85 * IN) == 680 and round(0.10 * IN) == 80

ALT = ("A drawing of two flat-roofed houses side by side. Over each, a broad arrow of sunlight labelled 800 W per "
       "square metre comes down. The left roof is white, labelled alpha equals 0.85, and a broad arrow goes back "
       "up from it. The right roof is black, labelled alpha equals 0.10, and only a thin arrow goes back up.")


def band(c, x, y0, y1, flux, color):
    w = K * flux / 2
    d = 1 if y1 > y0 else -1
    tip = y1 - d * 0.2
    c.region([(x - w, y0), (x - w, tip), (x - w - 0.1, tip), (x, y1), (x + w + 0.1, tip), (x + w, tip), (x + w, y0)],
             color=color, k=0.55, edge=color, width=0.3)


@figure("b2-02-ex-roof", size=(4.0, 2.2), aspect="equal", alt=ALT)
def ex_roof(c):
    for x0, k, a in ((0.0, 0.97, 0.85), (3.2, 0.1, 0.10)):
        c.region([(x0, 0), (x0 + 2.2, 0), (x0 + 2.2, 1.0), (x0, 1.0)], color="ink", k=0.88, edge="ink", width=0.6)
        c.region([(x0 - 0.1, 1.0), (x0 + 2.3, 1.0), (x0 + 2.3, 1.15), (x0 - 0.1, 1.15)], color="ink", k=k,
                 edge="ink", width=0.6)
        band(c, x0 + 0.6, 2.9, 1.2, IN, "series2")
        band(c, x0 + 1.6, 1.2, 2.9, a * IN, "series2")
        c.label((x0 + 1.1, 0.5), f"\\alpha = {a:.2f}", pos="center")
    c.label((0.6, 2.95), "800\\ \\mathrm{W/m^2}", pos="above")
    c.label((3.8, 2.95), "800\\ \\mathrm{W/m^2}", pos="above")
