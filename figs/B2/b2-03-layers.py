"""B2, Chapter 3, fig:ghg-layers, Section 2 (many layers). Left: two black layers over a surface, numbered from the
top, with the net flow F up through each gap (der:ghg-layers). Right: the temperatures for n = 1 to 4 black layers,
from sigma T_k^4 = k F with T_e = 255.4 K: the layers (hollow dots) at k^(1/4) T_e and the surface (full dot) at
(n + 1)^(1/4) T_e, which is 303.7, 336.1, 361.2 and 381.9 K. The top layer is always at T_e."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03 import T_E  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

TS = [(n + 1) ** 0.25 * T_E for n in range(1, 5)]
assert [round(t, 1) for t in TS] == [303.7, 336.1, 361.2, 381.9]

ALT = ("Two parts. Left: a diagram of a surface at the bottom and two tinted layers above it, labelled 1 at the top "
       "and 2 below, with space above. In each of the three gaps, between the surface and layer 2, between the "
       "layers, and above layer 1, an arrow points up labelled F. Right: a graph of temperature in kelvin, from 240 "
       "to 400, against the number of layers n from 1 to 4. Full dots for the surface rise from 304 at n equals 1 "
       "to 382 at n equals 4. Hollow dots mark the layers below each, the lowest always at 255 K.")


@figure("b2-03-layers", size=(5.3, 2.7), aspect="auto", alt=ALT)
def layers(c):
    # the drawing on the left, in a box from x = 0 to 3.4 and y = 0 to 4
    c.region([(0, -0.3), (3.0, -0.3), (3.0, 0), (0, 0)], color="ink", k=0.75)
    c.text((1.5, -0.6), "surface", pos="center")
    for k, y in ((1, 2.6), (2, 1.3)):
        c.region([(0, y), (3.0, y), (3.0, y + 0.2), (0, y + 0.2)], color="series1", k=0.7)
        c.label((3.1, y + 0.1), str(k), pos="right")
    for y0, y1 in ((0.05, 1.25), (1.55, 2.55), (2.85, 3.85)):
        c.arrow((1.5, y0), (1.5, y1), color="series1", width=1.6)
        c.label((1.58, (y0 + y1) / 2), "F", pos="right", color="series1")
    c.text((0.5, 3.6), "space", pos="center")
    # the plot on the right
    f = ph.Frame(c, (0.5, 4.5), (230, 400), box=(4.6, 0, 8.6, 3.8))
    f.axes("n", "T", "", "K", xticks=[1, 2, 3, 4], yticks=[240, 280, 320, 360, 400], grid=False)
    for n in range(1, 5):
        for k in range(1, n + 1):
            f.point(n, k ** 0.25 * T_E, None, hollow=True, color="series1")
        f.point(n, TS[n - 1], None, color="series2")
    c.text(tuple(f(1, TS[0] + 6)), "surface", pos="above", color="series2")
    c.text(tuple(f(1.12, T_E - 4)), "layers", pos="below right", color="series1")
