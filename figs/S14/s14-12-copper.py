"""S14, Chapter 12, fig:spr-copper (sec:spr-materials). The stress against the strain of a copper wire pulled to the
break, SKETCHED: a shape, not data, and not to scale (on a real graph the straight part is much steeper and shorter).
A straight line from the origin to P, the limit of proportionality; a smooth bend through the elastic limit; a long
rise that flattens to the largest stress; a short fall to the break. A dashed line from a point past the elastic
limit comes down parallel to the straight part and meets the strain axis at the permanent strain. No numbers.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

SLOPE = 4.0
XP, YP = 0.8, 3.2                   # P
XU, YU = 7.0, 5.4                   # the largest stress
XB = 9.0                            # the break
XEL = 1.0                           # the elastic limit
XUN = 6.5                           # the unloading starts here
B1, B2 = 4.0, 0.5                   # a fast and a slow bend after P
_E1, _E2 = np.exp(-B1 * (XU - XP)), np.exp(-B2 * (XU - XP))
# A1*B1 + A2*B2 = SLOPE (no kink at P) and A1*(1-_E1) + A2*(1-_E2) = YU - YP (the curve reaches U)
A2 = ((YU - YP) - SLOPE / B1 * (1 - _E1)) / ((1 - _E2) - B2 / B1 * (1 - _E1))
A1 = (SLOPE - A2 * B2) / B1


def stress(x):
    if x <= XP:
        return SLOPE * x
    if x <= XU:
        t = x - XP
        return YP + A1 * (1 - np.exp(-B1 * t)) + A2 * (1 - np.exp(-B2 * t))
    return YU - 0.2 * (x - XU) ** 2


_xs = np.linspace(XP, XU, 400)
assert all(np.diff([stress(x) for x in _xs]) > 0)      # the curve rises to U
assert all(np.diff([stress(x) for x in _xs], 2) < 0)   # and bends down all the way
assert abs(stress(XU) - YU) < 1e-9 and A1 > 0 and A2 > 0

ALT = ("A sketched graph of stress sigma, upward, against strain epsilon, across, with no numbers. A straight steep "
       "line rises from the origin to a dot marked limit of proportionality. The graph then bends, passes a second "
       "dot marked elastic limit, and rises more and more slowly over a long stretch to a highest dot marked largest "
       "stress. It then falls a little to a last dot marked break. A dashed line from a point on the long rise goes "
       "down to the strain axis, parallel to the first straight line; the gap from the origin to its foot is marked "
       "permanent strain.")


@figure("s14-12-copper", size=(4.4, 2.3), aspect="auto", alt=ALT)
def copper(c):
    f = ph.Frame(c, (0, 10), (0, 6.4))
    f.axes(r"\varepsilon", r"\sigma", "", "", xticks=[], yticks=[], grid=False, over=(0.15, 0.12))
    f.curve(stress, 0, XB, color="accent", n=600)
    yun = stress(XUN)
    xfoot = XUN - yun / SLOPE
    f.curve(lambda x: SLOPE * (x - xfoot), xfoot, XUN, color="accent", width=style.CTRL, dash="dashed")
    for x, words, at, pos in ((XP, "limit of proportionality", (1.0, 1.4), "right"),
                              (XEL, "elastic limit", (0.5, 5.9), "right"),
                              (XU, "largest stress", None, "above"),
                              (XB, "break", None, "right")):
        p = f(x, stress(x))
        c.point(tuple(p), color="ink", r=2.0)
        if at is None:
            c.text(tuple(p), words, pos=pos, gap=4)
        else:
            q = f(*at)
            c.path([tuple(p), tuple(q)], color="muted", width=style.GRID)
            c.text(tuple(q), words, pos=pos, gap=2)
    ph.dimension(c, tuple(f(0, 0)), tuple(f(xfoot, 0)), None, offset=-0.18)
    c.text(tuple(f(xfoot / 2, 0) + (0, -0.18)), "permanent strain", pos="below", gap=3)
