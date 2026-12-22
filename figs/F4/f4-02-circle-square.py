"""F4, Chapter 2, fig:ctr-circle-square. The integral of 1/z round three closed paths.

(a) The unit circle (ink), the square with the corners +-1 +- i (accent) and the square with the corners 2 +- i and
4 +- i (dashed), each run counterclockwise (arrows), and the point 0 (dot). (b) The imaginary part of the integral of
dz/z from the start of each path to the moving point, the angle turned, against the fraction l/L of the length
of the path run. The circle starts at 1 and its angle climbs at a steady rate to 2 pi. The square round 0 starts at the
corner -1 - i, and each side adds pi/2, reached at the fractions 1/4, 1/2, 3/4 and 1 (asserted). The square past 0
starts at 2 - i; its angle climbs to 2 arctan(1/2) = 0.9273 at the corner 2 + i and comes back down the left
side to 0 (asserted). The values come from sums of dz/z along the path, not from the angle.
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts, poly_pts

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 400
CIRCLE = circle_pts(0, 1.0, 0, 2 * np.pi, 4 * N + 1)
SQ0 = poly_pts([-1 - 1j, 1 - 1j, 1 + 1j, -1 + 1j], N)
SQ2 = poly_pts([2 - 1j, 4 - 1j, 4 + 1j, 2 + 1j], N)
FRAC = np.linspace(0, 1, 4 * N + 1)


def angle(zs):
    """The imaginary part of the running integral of dz/z, by the midpoint rule on the points of the path."""
    mid = (zs[1:] + zs[:-1]) / 2
    return np.concatenate([[0], np.cumsum((np.diff(zs) / mid).imag)])


ANG = {k: angle(zs) for k, zs in (("c", CIRCLE), ("s0", SQ0), ("s2", SQ2))}
assert abs(ANG["c"][-1] - 2 * math.pi) < 1e-5 and abs(ANG["s0"][-1] - 2 * math.pi) < 1e-5
assert all(abs(ANG["s0"][k * N] - k * math.pi / 2) < 1e-5 for k in range(5))
assert abs(ANG["s2"][-1]) < 1e-5
PEAK = 2 * math.atan(0.5)
assert round(PEAK, 4) == 0.9273 and abs(ANG["s2"].max() - PEAK) < 1e-5 and ANG["s2"].min() > -1e-5
assert abs(ANG["s2"][3 * N] - PEAK) < 1e-5

ALT = ("(a) A plane with axes x and y: a circle of radius 1 round the origin, a coloured square with its corners at "
       "plus and minus 1 round the origin, and a dashed square to the right, from 2 to 4 in x, which leaves the "
       "origin outside; arrows point counterclockwise, and a dot marks the origin. (b) A graph of the angle turned "
       "against the fraction of the length of the path, from 0 to 1. The circle gives a straight line from 0 to "
       "2 pi. The coloured square gives an almost straight line close to it, which rises by pi over 2 on each "
       "quarter and ends at 2 pi. The dashed square gives a small hump that rises to about 0.9 and falls back to 0.")


@figure("f4-02-circle-square", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def circle_square(a, b):
    a.view(-1.6, 4.9, -1.5, 1.6)
    zaxes(a, -1.4, 4.5, -1.3, 1.3, xticks=[3], yticks=[])
    a.path(xy(CIRCLE), color="ink", width=style.CURVE)
    a.path(xy(SQ0), color="accent", width=style.CURVE)
    a.path(xy(SQ2), color="ink", width=style.CURVE, dash="dashed")
    along(a, xy(CIRCLE), 0.17, color="ink", width=style.CURVE)
    along(a, xy(SQ0), 0.3, color="accent", width=style.CURVE)
    for t in (0.125, 0.625):
        along(a, xy(SQ2), t, color="ink", width=style.CURVE)
    a.point((0.0, 0.0), r=2.0)
    a.caption = "three closed paths"

    f = ph.Frame(b, (0, 1), (-1.0, 2 * math.pi), box=(0, 0, 2.4, 2.0))
    f.axes("\\ell/L", "\\mathrm{Im}\\int\\mathrm{d}z/z", xticks=[0, 0.25, 0.5, 0.75, 1],
           yticks=[0, math.pi / 2, math.pi, 3 * math.pi / 2, 2 * math.pi],
           yticklabels=["0", "\\pi/2", "\\pi", "3\\pi/2", "2\\pi"], grid=True, xat=0.0)
    f.curve((FRAC, ANG["c"]), color="ink", width=style.CURVE)
    f.curve((FRAC, ANG["s0"]), color="accent", width=style.CURVE)
    f.curve((FRAC, ANG["s2"]), color="ink", width=style.CURVE, dash="dashed")
    b.caption = "the angle turned"
