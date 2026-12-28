"""F5, Chapter 4, fig:drv-spline-speed. Bolt's speed from a natural cubic spline through his splits, Berlin 2009.

The splits are SPLITS of _f5_04 at the marks MARKS. The speed is 1/s'(x) for the natural spline s (natural of
_f5_04s): in accent through all eleven points, dashed through the points from 10 m on. The dots are the mean speeds
MID_V of _f5_04 at the middle of each 10 m. (a) The whole race. (b) From 40 m to 100 m, the spline through all points
with the dotted band v +- u(v), u(v) = v^2 (0.02 s) sqrt(sum w^2) from slope_weights. The accent dot is the top of the
spline, found every 0.001 m, and the hollow dot is the laser's 12.34 m/s at 67.9 m.
"""

import math

from _f5_04 import MARKS, MID_V, SPLITS, SPLIT_U
from _f5_04s import natural, slope_weights

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

_, S_ALL = natural(MARKS, SPLITS)
_, S_10 = natural(MARKS[1:], SPLITS[1:])
TOP_V, TOP_X = max((1 / S_ALL(k / 1000), k / 1000) for k in range(100001))


def band(x):
    """The standard uncertainty v^2 u(t) sqrt(sum w^2) of the spline speed at x."""
    return SPLIT_U * math.sqrt(sum(w * w for w in slope_weights(MARKS, x))) / S_ALL(x) ** 2


TOP_U = band(TOP_X)
assert f"{TOP_V:.2f} {TOP_X:.1f} {TOP_U:.2f}" == "12.37 64.6 0.56"

ALT = ("Two graphs of speed in metres per second against distance in metres. Left: speed from 4 to 12 over the whole"
       " race. An accent curve starts near 5 at 0 m, rises steeply to about 11.6 at 20 m, dips to about 11 at 25 m, "
       "and then rises to about 12.4 near 65 m before falling a little to about 11.8 at 100 m. A dashed curve starts"
       " near 9.8 at 10 m and rises without a dip, joining the accent curve after about 40 m. Ten dots near the "
       "curves rise from about 5.8 at 5 m to about 12.3 at 65 m and fall to about 11.9 at 95 m. A key in the lower "
       "right reads from 0 m for the accent line and from 10 m for the dashed line. Right: speed from 11 to 13 "
       "between 40 and 100 m. An accent curve rises from about 11.9 at 40 m to a flat top near 12.4 at 65 m and "
       "falls to about 11.8 at 100 m. Two dotted curves run above and below it, between 0.3 and 0.6 away, closest at"
       " the 10 m marks and farthest between them. An accent dot sits at the top of the curve. A hollow dot labelled"
       " laser sits on the curve just to its right.")


def key(c, g, y, text, color, width, dash):
    c.segment(g(52, y), g(64, y), color=color, width=width, dash=dash)
    c.text(g(66, y), text, pos="right")


@figure("f5-04-sprint", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def sprint(a, b):
    g = ph.Frame(a, (0, 104), (4, 13.6), box=(0, 0, 2.3, 1.7))
    g.axes("x", "v", "m", "m/s", xticks=[0, 20, 40, 60, 80, 100], yticks=[4, 6, 8, 10, 12], grid=False, xat=4)
    g.curve(lambda x: 1 / S_ALL(x), 0, 100, color="accent", n=500)
    g.curve(lambda x: 1 / S_10(x), 10, 100, color="ink", width=style.CTRL, dash="dashed", n=400)
    for k, v in enumerate(MID_V):
        g.point(5 + 10 * k, v, r=1.6)
    key(a, g, 7.0, "from 0 m", "accent", style.CURVE, "solid")
    key(a, g, 5.6, "from 10 m", "ink", style.CTRL, "dashed")
    a.caption = "the whole race"
    h = ph.Frame(b, (38, 102), (11, 13.1), box=(0, 0, 2.3, 1.7))
    h.axes("x", "v", "m", "m/s", xticks=[40, 60, 80, 100], yticks=[11, 12, 13], grid=False, xat=11, yat=38)
    h.curve(lambda x: 1 / S_ALL(x) + band(x), 40, 100, color="ink", width=style.CTRL, dash="dotted", n=240)
    h.curve(lambda x: 1 / S_ALL(x) - band(x), 40, 100, color="ink", width=style.CTRL, dash="dotted", n=240)
    h.curve(lambda x: 1 / S_ALL(x), 40, 100, color="accent", n=300)
    h.point(TOP_X, TOP_V, r=2.0, color="accent")
    h.point(67.9, 12.34, r=2.2, hollow=True, color="accent")
    b.text(h(67.9, 12.22), "laser", pos="below", color="accent")
    b.caption = "from 40 m"
