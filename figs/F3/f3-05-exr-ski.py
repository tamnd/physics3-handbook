"""F3, Chapter 5, fig:grd-exr-ski. The ski slope of exr:grd-ski, with grad h = -0.30 x - 0.40 y at each point.

The height h = 100 m - 0.30 x - 0.40 y on a patch of 100 m by 80 m (x to the east, y to the north), as grey bands
with straight contour lines every 10 m (20 m apart on the map, as |grad h| = 0.50). From a start S: the fall line
(accent) along -grad h, the unit vector (0.6, 0.8); a run toward the east; and a run at 30 degrees to the fall line, on
its north side. The slopes of the runs are what the exercise asks for, so the figure gives no number for them.
"""

import math

import numpy as np
from _f3_05 import level_label, sample, shade

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

G = np.array([-0.30, -0.40])


def h(x, y):
    return 100 + G[0] * x + G[1] * y


BOX = (0.0, 100.0, 0.0, 80.0)
GRID = sample(h, BOX, 60)
LEVELS = list(range(40, 100, 10))
S = np.array([20.0, 10.0])
FALL = -G / np.hypot(*G)
assert np.allclose(FALL, (0.6, 0.8))
TURN = math.radians(30)
RUN = np.array([FALL[0] * math.cos(TURN) - FALL[1] * math.sin(TURN),
                FALL[0] * math.sin(TURN) + FALL[1] * math.cos(TURN)])
L = 62.0

ALT = ("A patch of a ski slope seen from above, 100 metres wide and 80 metres deep, with north up. "
       "Straight contour lines "
       "run from the upper left to the lower right, 10 metres apart in height and marked from 90 metres at the lower "
       "left to 50 metres at the upper right; the grey is darker where the ground is higher, at the lower left. From a "
       "start S near the lower left, three lines go out: a coloured line, the fall line, at a right angle to the "
       "contour lines toward the upper right; a dark line straight to the east; and a dark line at 30 degrees to the "
       "fall line, on its north side, toward the top of the map.")


@figure("f3-05-exr-ski", size=(HALF + 0.5, 2.4), alt=ALT)
def ski(c):
    lines = shade(c, GRID, LEVELS, light=0.95, dark=0.6, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    for lev, near in ((90, (3, 23)), (70, (70, 22.5)), (50, (82, 63.5))):
        level_label(c, lines[lev], rf"{lev}\ \mathrm{{m}}", near)
    c.arrow(S, S + L * FALL, color="accent", width=style.CURVE)
    c.arrow(S, S + (60.0, 0.0), color="ink", width=style.VECTOR)
    c.arrow(S, S + L * RUN, color="ink", width=style.VECTOR)
    c.angle(S, S + FALL, S + RUN, r"30^\circ", r=26.0)
    c.point(S, r"\mathrm{S}", pos="below left", color="ink")
    c.text(S + L * FALL, "fall line", pos="below right", size="footnotesize", color="accent", halo=True)
    c.text(S + (60.0, 0.0), "east", pos="above", size="footnotesize", halo=True)
    ph.coord_axes(c, origin=(4, 60), length=12, labels=("x", "y"))
