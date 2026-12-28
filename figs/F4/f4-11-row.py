"""F4, Chapter 11, fig:grn-row. An even load as a row of eight point loads, and the sum of their tents.

In units with L = 1 and w/FT = 1, the depth drawn three times larger. Eight slices of width h = 1/8, each a load h at
its centre x_j = (j + 1/2)/8. (a) The row of slices along the top and the eight tents h G(x, x_j), thin. (b) Their sum
(accent, dots at the corners) against the parabola x(1 - x)/2 (thin). At every corner the sum is deeper than the
parabola by the same h^2/8 = 1/512, 1/64 of the sag 1/8 at the middle (asserted).
"""

import numpy as np

from _f4_11 import post

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

N, K = 8, 3.0
H = 1 / N
XJ = (np.arange(N) + 0.5) * H
XS = np.linspace(0, 1, 401)


def tent(x, xp):
    return np.minimum(x, xp) * (1 - np.maximum(x, xp))


total = lambda x: sum(H * tent(x, xj) for xj in XJ)
gap = [float(total(x)) - x * (1 - x) / 2 for x in XJ]
assert max(abs(g - H * H / 8) for g in gap) < 1e-12 and abs((H * H / 8) / (1 / 8) - 1 / 64) < 1e-12

ALT = ("(a) A level cord with a row of eight equal slices of load along the top, a dot at the centre of each, and "
       "under it eight thin tents, one for each slice. (b) The sum of the eight tents, a polygon with a highlighted "
       "dot at each corner, against a thin parabola: the corners lie a little deeper than the parabola, all by the "
       "same small amount.")


def base(c):
    f = ph.Frame(c, (0, 1), (-0.43, 0.13), box=(0, 0, 2.4, 1.34))
    c.path([f(0, 0), f(1, 0)], color="muted", width=style.CONSTR, dash="dashed")
    post(c, f(0, 0), "left")
    post(c, f(1, 0), "right")
    return f


@figure("f4-11-row", size=(FULL, 1.7), panels=2, share=True, alt=ALT)
def row(a, b):
    f = base(a)
    for j, xj in enumerate(XJ):
        a.path([f(j * H, 0.04), f((j + 1) * H, 0.04), f((j + 1) * H, 0.10), f(j * H, 0.10)], color="ink",
               width=style.CTRL, closed=True, fill=tint("accent", 0.75))
        a.point(f(xj, 0.07), color="ink", r=1.2)
        a.path([f(0, 0), f(xj, -K * H * float(tent(xj, xj))), f(1, 0)], color="ink", width=style.CTRL)
    a.caption = "eight slices"

    g = base(b)
    g.curve((XS, -K * XS * (1 - XS) / 2), color="ink", width=style.CTRL)
    b.path([g(0, 0)] + [g(x, -K * float(total(x))) for x in XJ] + [g(1, 0)], color="accent", width=style.CURVE)
    for x in XJ:
        g.point(x, -K * float(total(x)), color="accent", r=1.8)
    b.caption = "the sum and the parabola"
