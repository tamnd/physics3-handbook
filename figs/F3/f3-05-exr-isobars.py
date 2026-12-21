"""F3, Chapter 5, fig:grd-exr-isobars. Straight isobars over a sea, for exr:grd-weather-map.

The pressure p = 1017.2 hPa - 0.016 hPa/km y on a patch of 1000 km by 900 km (y to the north), as grey bands
(darker is higher) with the isobars 1016, 1012, 1008 and 1004 hPa, 250 km apart (asserted). On a parcel of air in the
middle: the push of the pressure (accent), across the isobars toward the low pressure, and the wind, at 15 degrees
to the isobars, with the low pressure on its left as in the northern half of the Earth. The lengths of the arrows are
not to a scale.
"""

import math

import numpy as np
from _f3_05 import sample, shade

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def p(x, y):
    return 1017.2 - 0.016 * y


LEVELS = [1004, 1008, 1012, 1016]
YS = {lev: (1017.2 - lev) / 0.016 for lev in LEVELS}
assert all(abs(YS[a] - YS[b] - 250) < 1e-9 for a, b in ((1004, 1008), (1008, 1012), (1012, 1016)))
BOX = (0.0, 1000.0, 0.0, 900.0)
GRID = sample(p, BOX, 40)
PARCEL = np.array([430.0, 450.0])
WIND = math.radians(15)

ALT = ("A patch of sea seen from above, with north up. Four straight lines of equal pressure run from west to east, "
       "250 kilometres apart, marked from 1016 hectopascals at the bottom to 1004 at the top; the grey is darker at "
       "the bottom, where the pressure is higher. A small square in the middle is a parcel of air. A coloured arrow "
       "from it points straight north, across the lines, toward the lower pressure, and is marked push. A dark arrow, "
       "marked wind, points east and a little north, nearly along the lines.")


@figure("f3-05-exr-isobars", size=(WIDE - 0.6, 2.7), alt=ALT)
def isobars(c):
    shade(c, GRID, LEVELS, light=0.96, dark=0.7, width=style.CTRL, line="ink")
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    for lev in LEVELS:
        c.label((x0, YS[lev]), rf"{lev}\ \mathrm{{hPa}}", pos="left", size="footnotesize")
    ph.dimension(c, (860, YS[1008]), (860, YS[1004]), r"250\ \mathrm{km}", offset=0.0)
    s = 40.0
    c.path([PARCEL + (-s, -s), PARCEL + (s, -s), PARCEL + (s, s), PARCEL + (-s, s)], color="ink",
           width=style.VECTOR, closed=True, fill="white")
    c.arrow(PARCEL + (0, s), PARCEL + (0, 230), color="accent", width=style.CURVE)
    c.text(PARCEL + (0, 230), "push", pos="above", size="footnotesize", color="accent", halo=True)
    w = np.array([math.cos(WIND), math.sin(WIND)])
    c.arrow(PARCEL + s * w / max(abs(w)), PARCEL + 330 * w, color="ink", width=style.CURVE)
    c.text(PARCEL + 330 * w, "wind", pos="right", size="footnotesize", halo=True)
    c.text((x1 / 2, y1), "lower pressure", pos="above", size="footnotesize")
    c.text((x1 / 2, y0), "higher pressure", pos="below", size="footnotesize")
