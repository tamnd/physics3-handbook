"""F4, Chapter 2, fig:ctr-exr-poles. The function of exr:ctr-read-poles, f = 1/((z - 1)(z + 1)^2).

(a) The level curves |f| = 0.5, 1, 2, 4 and 8 (ph.contour of |(z - 1)(z + 1)^2| = 1/level on -3 <= x <= 3,
-2 <= y <= 2) and the circle |z - 1| = 1 (dashed); the poles are not marked, for the reader finds them. (b) |f|
against the distance s from each pole along the real axis away from the other one, for 0.01 <= s <= 10, on
logarithmic scales with a grid at the powers of 10: from the pole at 1, z = 1 + s and |f| = 1/(s(2 + s)^2) (ink);
from the pole at -1, z = -1 - s and |f| = 1/(s^2 (2 + s)) (accent). At s = 0.01 the values are 24.75 and 4975.1, and
s|f| and s^2|f| there are 0.2475 and 0.4975, close to the |a_-1| = 1/4 and |a_-2| = 1/2 of the solution (asserted).
"""

import numpy as np
from _f4_01 import zaxes
from _f4_02 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [0.5, 1, 2, 4, 8]
S = np.logspace(-2, 1, 301)
RIGHT = 1 / (S * (2 + S) ** 2)
LEFT = 1 / (S * S * (2 + S))
assert round(float(RIGHT[0]), 2) == 24.75 and round(float(LEFT[0]), 1) == 4975.1
assert round(float(S[0] * RIGHT[0]), 4) == 0.2475 and round(float(S[0] ** 2 * LEFT[0]), 4) == 0.4975


def mod(x, y):
    z = complex(x, y)
    return abs((z - 1) * (z + 1) ** 2)


ALT = ("(a) A plane with axes x and y. Families of closed level curves surround two points on the real axis, at 1 "
       "and at minus 1; the curves round minus 1 are larger, and the outermost curves enclose both points. A dashed "
       "circle of radius 1 is centred on 1. (b) A graph on logarithmic scales, with a grid at the powers of 10, of "
       "the size of the function against the distance from each pole, from 0.01 to 10. The dark curve, from the "
       "right pole, falls along a straight line of slope minus 1 near the pole; the coloured curve, from the left "
       "pole, starts higher and falls along a line of slope minus 2.")


@figure("f4-02-exr-poles", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def exr_poles(a, b):
    box = (-3.0, 3.0, -2.0, 2.0)
    a.view(-3.3, 3.6, -2.3, 2.5)
    zaxes(a, -3.1, 3.1, -2.1, 2.1, xticks=[-3, -2, -1, 1, 2, 3], yticks=[-2, -1, 1, 2])
    for lev in LEVELS:
        for pts in ph.contour(mod, box, 1 / lev, n=300):
            a.path(pts, color="ink", width=style.VECTOR)
    a.circle((1.0, 0.0), 1.0, color="ink", width=style.CTRL, dash="dashed")
    a.caption = "level curves"

    xs, xl = log_ticks(-2, 1)
    ys, yl = log_ticks(-4, 4)
    f = ph.Frame(b, (-2, 1), (-4, 4), box=(0, 0, 2.4, 2.0))
    f.axes("s", "|f|", xticks=xs, yticks=ys, xticklabels=xl, yticklabels=yl, grid=True)
    f.curve((np.log10(S), np.log10(RIGHT)), color="ink", width=style.CURVE)
    f.curve((np.log10(S), np.log10(LEFT)), color="accent", width=style.CURVE)
    b.caption = "near each pole"
