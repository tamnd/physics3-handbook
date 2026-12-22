"""F4, Chapter 2, fig:ctr-predict. Three closed paths for the integral of 1/z.

The unit circle (ink), the square with the corners +-1 +- i (accent) and the square with the corners 2 +- i and
4 +- i (dashed), each with arrows for the counterclockwise direction, and the point 0 (dot), where 1/z blows up.
The first two paths go round 0 and the third leaves it outside (asserted from the winding of the angle).
"""

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts, poly_pts

from phb.figlib import WIDE, figure, style

CIRCLE = circle_pts(0, 1.0, 0, 2 * np.pi, 400)
SQ0 = poly_pts([-1 - 1j, 1 - 1j, 1 + 1j, -1 + 1j])
SQ2 = poly_pts([2 - 1j, 4 - 1j, 4 + 1j, 2 + 1j])


def turns(zs):
    return round(float(np.sum(np.diff(np.unwrap(np.angle(zs))))) / (2 * np.pi), 9)


assert turns(CIRCLE) == 1.0 and turns(SQ0) == 1.0 and turns(SQ2) == 0.0

ALT = ("A plane with axes x and y. A circle of radius 1 round the origin, a square with its corners at plus and minus "
       "1 in each direction round the same origin, in colour, and a dashed square to the right, from 2 to 4 in x "
       "and from minus 1 to 1 in y, which does not enclose the origin. Arrows on each path point counterclockwise. "
       "A dot marks the origin.")


@figure("f4-02-predict", size=(WIDE, 1.9), alt=ALT)
def predict(c):
    c.view(-1.6, 4.9, -1.45, 1.55)
    zaxes(c, -1.4, 4.5, -1.3, 1.3, xticks=[-1, 1, 2, 3, 4], yticks=[-1, 1])
    c.path(xy(CIRCLE), color="ink", width=style.CURVE)
    c.path(xy(SQ0), color="accent", width=style.CURVE)
    c.path(xy(SQ2), color="ink", width=style.CURVE, dash="dashed")
    along(c, xy(CIRCLE), 0.17, color="ink", width=style.CURVE)
    along(c, xy(SQ0), 0.5, color="accent", width=style.CURVE)
    along(c, xy(SQ2), 0.375, color="ink", width=style.CURVE)
    along(c, xy(SQ2), 0.875, color="ink", width=style.CURVE)
    c.point((0.0, 0.0), r=2.0)
