"""E3, Chapter 5, fig:pol-exr-ellipse (an exercise). The path of the tip of E at one point as the receiver sees it, on a
grid of 1 V/m: E_x = E0x cos(wt), E_y = E0y cos(wt + delta) with E0x = 3 V/m, E0y = 2 V/m and delta = 30 degrees.
It fits the dashed rectangle from -3 to 3 by -2 to 2, crosses the E_y axis at +-1.0 V/m (E0y |sin delta|), and its
major axis is at psi = 32.2 degrees, in the first and third quadrants (tilt of _e3_05); the tip turns clockwise
(sense of _e3_05). All asserted. The figure shows neither delta nor psi nor the crossing values as labels: the
exercise asks for them.
"""

import math

import numpy as np

from _e3_05 import W, sense, tilt, tip
from phb.figlib import figure, style
from phb.figlib import physics as ph

E0X, E0Y, DELTA = 3.0, 2.0, 30.0
assert sense(E0X, E0Y, DELTA) == -1
assert round(tilt(E0X, E0Y, DELTA), 1) == 32.2
assert np.allclose(tip(E0X, E0Y, DELTA, math.pi / 2), (0, -1.0)) and np.allclose(tip(E0X, E0Y, DELTA, 1.5 * math.pi),
                                                                                  (0, 1.0))
_p = tip(E0X, E0Y, DELTA, np.linspace(0, 2 * math.pi, 4001))
assert abs(_p[:, 0].max() - 3) < 1e-6 and abs(_p[:, 1].max() - 2) < 1e-6

ALT = ("A grid of squares of 1 volt per metre, with E x from minus 3 to 3 across and E y from minus 2 to 2 up. A "
       "tilted ellipse fits a dashed rectangle that fills the grid and touches each of its four sides. Its long "
       "axis runs from the lower left to the upper right. An arrow on the ellipse shows that the tip goes round "
       "clockwise.")


@figure("e3-05-exr-ellipse", size=(W(0.6), 2.4), alt=ALT)
def exr_ellipse(c):
    # the axes with their numbers along the bottom and the left, just outside the grid
    f = ph.Frame(c, (-3.45, 3.2), (-2.45, 2.2))
    f.axes("E_x", "E_y", "V/m", "V/m", xticks=range(-3, 4), yticks=range(-2, 3), grid=False, over=0.35)
    c.grid(-3, 3, -2, 2, 1.0)
    c.segment((-3, 0), (3, 0), color="muted", width=style.CTRL)
    c.segment((0, -2), (0, 2), color="muted", width=style.CTRL)
    c.polygon([(-3, -2), (3, -2), (3, 2), (-3, 2)], color="ink", width=style.CTRL, dash="dashed")
    wt = np.linspace(0, 2 * math.pi, 361)
    c.curve(tip(E0X, E0Y, DELTA, wt), closed=True)
    ts = np.linspace(0.95, 1.3, 12)          # on the lower right branch, inside a square of the grid
    piece = tip(E0X, E0Y, DELTA, ts)
    assert np.sign(piece[0][0] * piece[-1][1] - piece[0][1] * piece[-1][0]) == -1
    c.path(piece, color="accent", width=style.CURVE, arrow="->")
