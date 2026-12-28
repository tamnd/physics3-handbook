"""F6, Chapter 4, fig:bay-grid2. The posterior of the offset delta and the deceleration q0 from 955 supernovae.

The supernovae of DES-SN5YR below z = 0.5, each modulus Gaussian about Mu70(z, q0) + delta with its own uncertainty
MUERR_FINAL (statistical only), flat priors, on a grid of 128 by 120 cells. The two closed curves enclose 68 and 95
percent of the posterior; the dot is the mode. The curves above and to the right are the marginal posteriors of delta
and of q0, the sums of the grid over the other parameter: delta = 0.032 +- 0.008 and q0 = -0.449 +- 0.027, with a
correlation of 0.84.
"""
import numpy as np

from _f6_04 import BOX2, DX2, DY2, LP2, MX2, MY2, P2, R2, SX2, SY2, XS2, YS2, level

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L68, L95 = level(P2, DX2, DY2, 0.68), level(P2, DX2, DY2, 0.95)
I, J = np.unravel_index(np.argmax(P2), P2.shape)
TOP = LP2(XS2[I], YS2[J])
PX, PY = P2.sum(1) * DY2, P2.sum(0) * DX2
VIEW = (0.008, 0.056, -0.54, -0.36)  # the part of the grid that the map shows
assert abs(-2 * TOP - 854.3) < 0.3 and abs(R2 - 0.835) < 0.005


def dens(x, y):
    return float(np.exp(LP2(x, y) - TOP)) * P2.max()


ALT = ("A map of q0, from -0.54 to -0.36, up, against delta, from 0.008 to 0.056, across. Two nested tilted ovals run from "
       "lower left to upper right around a dot at delta = 0.032, q0 = -0.45; the inner one spans about 0.02 to 0.04 "
       "in delta, the outer one about 0.016 to 0.048. Above the map a bell curve peaks over 0.032; to its right a "
       "bell curve on its side peaks at -0.45.")


@figure("f6-04-grid2", size=(FULL, 2.6), aspect="auto", alt=ALT)
def grid2(c):
    f = ph.Frame(c, VIEW[:2], VIEW[2:], box=(0, 0, 3.0, 1.9))
    f.axes("\\Delta", "q_0", "", "", xticks=[0.016, 0.032, 0.048], yticks=[-0.5, -0.45, -0.4],
           grid=False, over=0.1)
    for lev, color in ((L95, "ink"), (L68, "accent")):
        for pts in ph.contour(dens, VIEW, lev, n=120):
            if len(pts) > 1:
                c.path(f.pts(pts[:, 0], pts[:, 1]), color=color, width=style.CURVE)
    f.point(XS2[I], YS2[J], r=1.8, color="accent")
    sx = (XS2 >= VIEW[0]) & (XS2 <= VIEW[1])
    sy = (YS2 >= VIEW[2]) & (YS2 <= VIEW[3])
    top = ph.Frame(c, VIEW[:2], (0, PX.max() * 1.05), box=(0, 2.2, 3.0, 2.65))
    top.curve((XS2[sx], PX[sx]), color="ink", width=style.CTRL)
    c.segment(top(VIEW[0], 0), top(VIEW[1], 0), color="muted", width=style.GRID)
    side = ph.Frame(c, (0, PY.max() * 1.05), VIEW[2:], box=(3.2, 0, 3.65, 1.9))
    side.curve((PY[sy], YS2[sy]), color="ink", width=style.CTRL)
    c.segment(side(0, VIEW[2]), side(0, VIEW[3]), color="muted", width=style.GRID)
