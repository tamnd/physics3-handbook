"""F3, Chapter 5, fig:grd-gradient-map. The gradient of a hill with two tops, at marked points of its contour map.

The hill two_tops of _f3_05 (a high top of about 100 m and a lower one of about 75 m), as grey bands with contour
lines every 10 m. At the points of a grid every 150 m the arrow of grad h starts at the point, crosses the contour
line at a right angle and points uphill, with a length of 400 m of the map per unit of slope. Where the slope is
less than 0.05 (near the tops, at the saddle and on the flat ground) only the dot is left.
"""

import math

import numpy as np
from _f3_05 import grad, level_label, sample, shade, two_tops

from phb.figlib import FULL, figure, style

BOX = (-800.0, 750.0, -500.0, 500.0)
GRID = sample(two_tops, BOX, 150)
LEVELS = list(range(10, 100, 10))
SCALE = 400.0                                  # m of the map per unit of slope
LEAST = 0.05                                   # no arrow below this slope
XS = np.arange(-725.0, 700.0, 150.0)
YS = np.arange(-425.0, 450.0, 150.0)

# the slope is largest on the flanks of the high top and near zero at its top
assert np.hypot(*grad(two_tops, 250.0, 50.0)) < 0.03
assert max(np.hypot(*grad(two_tops, x, y)) for x in XS for y in YS) > 0.2

ALT = ("A contour map of a long hill with two tops, shaded in grey, darker where it is higher, with contour lines "
       "every 10 metres. The higher top is on the right and a lower top on the left. Dots mark the points of a "
       "square grid. From most dots an arrow points uphill, across the contour line at a right angle. The arrows "
       "are long on the steep flanks of the high top, where the lines are close together, and short or missing "
       "near the two tops, between them and on the flat ground near the edges.")


@figure("f3-05-gradient-map", size=(FULL, 3.42), alt=ALT)
def gradient_map(c):
    lines = shade(c, GRID, LEVELS, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    for x in XS:
        for y in YS:
            g = grad(two_tops, x, y)
            n = math.hypot(*g)
            if n >= LEAST:
                c.path([(x, y), (x + SCALE * g[0], y + SCALE * g[1])], color="accent", width=style.VECTOR,
                       arrow="->")
            c.point((x, y), color="ink", r=1.2)
    for lev, near in ((10, (-760, 330)), (30, (520, -420)), (50, (-250, 330)), (90, (330, 110))):
        level_label(c, lines[lev], rf"{lev}", near)
    c.text((250, 50), "top", pos="center", size="footnotesize", halo=True)
    c.text((-330, -60), "top", pos="center", size="footnotesize", halo=True)
