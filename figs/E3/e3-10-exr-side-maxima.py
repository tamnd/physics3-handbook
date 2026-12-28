"""E3, Chapter 10, fig:dif-exr-side-maxima. The two sides of tan(beta) = beta, whose crossings are the tops of the
side bands of a slit (exr:dif-side-maxima).

Against beta / pi from 0 to 3: the curve tan(beta) (accent) in its branches between the asymptotes at
beta / pi = 0.5, 1.5 and 2.5 (dotted lines), cut to the vertical range -2 to 12; and the line beta (ink). They cross
at beta = 0 and near beta / pi = 1.4303 and 2.4590 (asserted in _e3_10b), a little before 1.5 and 2.5; these two
crossings are marked with dots and no numbers, since the exercise asks for them.
"""

import math

import numpy as np

from _e3_10b import SIDE_B, W
from phb.figlib import figure, style
from phb.figlib import physics as ph

Y0, Y1 = -2.0, 12.0
CROSS = [b / math.pi for b in SIDE_B]
assert all(1.4 < x < 1.5 for x in CROSS[:1]) and 2.4 < CROSS[1] < 2.5

ALT = ("A graph against beta over pi from 0 to 3, the vertical axis from minus 2 to 12. The curve tan beta rises "
       "in steep branches between dotted asymptotes at 0.5, 1.5 and 2.5. The straight line beta rises from 0 to "
       "about 9.4. Apart from the origin, the line meets the branches at two marked points, a little before 1.5 "
       "and a little before 2.5.")


@figure("e3-10-exr-side-maxima", size=(W(0.75), 2.2), alt=ALT)
def side_maxima(c):
    f = ph.Frame(c, (0.0, 3.0), (Y0, Y1), box=(0, 0, 3.0, 2.2))
    f.axes(r"\beta/\pi", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[-2, 0, 4, 8, 12], grid=False, over=0.12)
    c.segment(f(0.0, 0.0), f(3.0, 0.0), color="ink", width=style.CONSTR)
    for x in (0.5, 1.5, 2.5):
        c.segment(f(x, Y0), f(x, Y1), color="ink", width=style.CONSTR, dash="dotted")
    f.curve(([0.0, 3.0], [0.0, 3 * math.pi]), color="ink", width=style.VECTOR)
    for lo, hi in ((0.0, 0.5), (0.5, 1.5), (1.5, 2.5), (2.5, 3.0)):
        xs = np.linspace(lo + (1e-4 if lo > 0 else 0.0), hi - (1e-4 if hi < 3.0 else 0.0), 20001)
        ys = np.tan(math.pi * xs)
        keep = (ys >= Y0) & (ys <= Y1)
        xs, ys = xs[keep], ys[keep]
        # points about 0.015 apart along the curve in the drawing, so that they do not crowd where it is flat
        s = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(xs), np.diff(ys) * 2.2 / (Y1 - Y0)))])
        idx = np.unique(np.concatenate([np.searchsorted(s, np.arange(0.0, s[-1], 0.015)), [len(xs) - 1]]))
        f.curve((xs[idx], ys[idx]), color="accent", width=style.CURVE)
    for x in CROSS:
        f.point(x, math.pi * x, color="ink", r=2.0)
    c.label(f(2.95, 3 * math.pi * 0.983), r"\beta", pos="above left", gap=2)
    c.label(f(1.42, Y1), r"\tan\beta", pos="left", gap=3, color="accent")
