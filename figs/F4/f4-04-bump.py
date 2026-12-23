"""F4, Chapter 4, fig:dlt-bump. A test function, and the delta and its derivative as rules on it.

The bump moved to the right, phi(x) = exp(-1/(1 - (x - 1/2)^2)) for |x - 1/2| < 1 and 0 outside, with
phi(0) = 0.263597 and phi'(0) = 0.468617 (asserted). (a) phi (ink) and phi' (ink, dashed) for x from -1 to 2.
(b) <delta_eps, phi> (series1) and <delta_eps', phi> (series2) for the Gaussian pulse of width eps, by the trapezoid
rule on 40001 points of (-1/2, 3/2), against log10 eps from -2 to 0; at eps = 0.3, 0.1 and 0.03 they are 0.227558,
0.256938, 0.262988 and -0.377255, -0.477030, -0.469641 (asserted to 2e-6). Dashed lines at phi(0) and -phi'(0).
"""

import math

import numpy as np
from _f4_04 import pulse

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def bump(x):
    x = np.asarray(x, float)
    u = x - 0.5
    inside = np.abs(u) < 1
    return np.where(inside, np.exp(-1 / np.where(inside, 1 - u * u, 1.0)), 0.0)


def dbump(x):
    x = np.asarray(x, float)
    u = x - 0.5
    inside = np.abs(u) < 1
    w = np.where(inside, 1 - u * u, 1.0)
    return np.where(inside, np.exp(-1 / w) * (-2 * u / w ** 2), 0.0)


P0, D0 = float(bump(0.0)), float(dbump(0.0))
assert round(P0, 6) == 0.263597 and round(D0, 6) == 0.468617
XS = np.linspace(-0.5, 1.5, 40001)
PH = bump(XS)


def act(e):
    p = pulse(XS, e)
    return float(np.trapezoid(p * PH, XS)), float(np.trapezoid(-XS / (e * e) * p * PH, XS))


for e, w0, w1 in ((0.3, 0.227558, -0.377255), (0.1, 0.256938, -0.477030), (0.03, 0.262988, -0.469641)):
    v0, v1 = act(e)
    assert abs(v0 - w0) < 2e-6 and abs(v1 - w1) < 2e-6
LE = np.linspace(-2, 0, 121)
VALS = np.array([act(10 ** le) for le in LE])
X = np.linspace(-1, 2, 1201)

ALT = ("(a) A smooth hump that is zero left of minus 0.5 and right of 1.5 and peaks at 0.37 at x equals 0.5, and its "
       "slope drawn dashed, positive on the left and negative on the right. (b) Two curves against the width of "
       "the pulse on a logarithmic scale from 0.01 to 1. One rises from about 0.15 at the widest pulse to the dashed "
       "line at 0.26; the other falls from about minus 0.06, dips a little below the dashed line at minus 0.47 and "
       "settles on it.")


@figure("f4-04-bump", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def bump_fig(a, b):
    f = ph.Frame(a, (-1, 2), (-1.2, 1.2), box=(0, 0, 2.3, 1.6))
    f.axes("x", "\\varphi,\\ \\varphi'", xticks=[-1, -0.5, 0, 0.5, 1, 1.5, 2],
           xticklabels=["-1", "", "0", "", "1", "", "2"],
           yticks=[-1, 0, 1], grid=False, xat=-1.2)
    a.path([f(-1, 0.0), f(2, 0.0)], color="muted", width=style.GRID)
    a.path([f(0.0, -1.2), f(0.0, 1.2)], color="muted", width=style.GRID)
    f.curve((X, bump(X)), color="ink", width=style.CURVE)
    f.curve((X, dbump(X)), color="ink", width=style.VECTOR, dash="dashed")
    f.point(0.0, P0, r=1.6)
    a.label(f(0.55, 0.4), "\\varphi", pos="above", size="small")
    a.label(f(1.45, -0.85), "\\varphi'", pos="right", size="small")
    a.caption = "a test function"

    g = ph.Frame(b, (-2, 0), (-0.8, 0.4), box=(0, 0, 2.3, 1.6))
    g.axes("\\varepsilon", "\\langle T, \\varphi\\rangle", xticks=[-2, -1, 0],
           xticklabels=["0.01", "0.1", "1"],
           yticks=[-0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4], grid=False, xat=-0.8)
    b.path([g(-2, 0.0), g(0, 0.0)], color="muted", width=style.GRID)
    for y in (P0, -D0):
        b.path([g(-2, y), g(0, y)], color="ink", width=style.CTRL, dash="dashed")
    g.curve((LE, VALS[:, 0]), color="series1", width=style.CURVE, dash=style.SERIES_DASH[0])
    g.curve((LE, VALS[:, 1]), color="series2", width=style.CURVE, dash=style.SERIES_DASH[1])
    b.label(g(-1.5, P0), "\\varphi(0)", pos="above", size="small")
    b.label(g(-1.5, -D0), "-\\varphi'(0)", pos="below", size="small")
    b.caption = "the rules on $\\varphi$"
