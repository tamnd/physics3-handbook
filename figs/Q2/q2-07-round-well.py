"""Q2, Chapter 7, fig:agm-round-well. The levels of a round well with hard walls, column by column.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import LETTERS, LEVELS  # noqa: E402

ALT = ("Seven columns of levels for l from 0 to 6, with the energy in units of the lowest level from 0 to 12. s: 1, 4 and 9 with one short "
       "line each. p: 2.05 and 6.05 with three lines. d: 3.37 and 8.38 with five. f: 4.95 and 11.00 with seven. g: 6.78 with nine. h: "
       "8.87 with eleven. i: 11.20 with thirteen. The names 1s, 1p, 1d, 2s and so on stand above the levels.")


@figure("q2-07-round-well", size=(FULL, 3.5), alt=ALT)
def well(c):
    k, d, g = 0.5, 0.13, 0.05
    c.arrow((0, 0), (0, 12.6 * k), color="ink", width=style.AXIS)
    c.label((0, 12.6 * k), r"E/E_\mathrm{1s}", pos="above", size="footnotesize")
    for e in range(0, 13, 2):
        c.tick((0, k * e), (1, 0))
        c.label((0, k * e), str(e), pos="left", size="footnotesize", gap=3, tick=True)
        c.segment((0, k * e), (12.0, k * e), color="light", width=style.GRID, layer=0)
    x = 0.35
    for l in range(7):
        w = (2 * l + 1) * (d + g) - g
        room = max(w, 0.6)
        mid = x + room / 2
        for e, j, name in LEVELS:
            if j != l:
                continue
            for i in range(2 * l + 1):
                u = mid - w / 2 + i * (d + g)
                c.segment((u, k * e), (u + d, k * e), color="accent", width=style.CURVE)
            c.label((mid, k * e), r"\mathrm{" + name + "}", pos="above", size="footnotesize", gap=2)
        c.label((mid, 0), r"\vphantom{\mathrm{fp}}\mathrm{" + LETTERS[l] + "}", pos="below", size="footnotesize", gap=3)
        c.label((mid, -0.42), (f"l = {l}" if l == 0 else str(l)), pos="below", size="footnotesize", gap=3)
        x += room + 0.42
