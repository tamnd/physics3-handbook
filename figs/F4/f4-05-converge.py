"""F4, Chapter 5, fig:lpl-converge. Where the transform of e^(at) exists.

(a) The weighted signal e^(at) e^(-st) = e^((a - s)t) for a = 1 and s = 0.5 (dashed, it grows), s = 1 (dotted, it
stays at 1) and s = 2 (accent, it decays, with the area 1/(s - a) = 1 shaded), for 0 <= t <= 4. (b) The s plane with
the pole of 1/(s - a) at s = 1 (accent cross) and the half plane Re s > 1, where the integral converges, shaded.
"""

import numpy as np
from _f4_05 import cross, splane

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = 1.0
T = np.linspace(0, 4, 401)
G = {0.5: np.exp((A - 0.5) * T), 1.0: np.ones_like(T), 2.0: np.exp((A - 2.0) * T)}
TT = np.linspace(0, 40, 40001)
g = np.exp((A - 2.0) * TT)
assert abs(float(np.sum((g[1:] + g[:-1]) / 2 * np.diff(TT))) - 1.0) < 1e-6

ALT = ("(a) Three curves against time from 0 to 4, all starting at 1: a dashed one that grows past the top of the "
       "graph, a dotted flat line at 1, and a coloured one that decays towards 0 with the area under it shaded. "
       "(b) A plane with the axes Re s and Im s, a cross on the real axis at 1, and the half plane to the right of "
       "the vertical line through the cross shaded.")


@figure("f4-05-converge", size=(FULL, 1.8), panels=2, ratios=(1.4, 1.0), share=False, alt=ALT)
def converge(a, b):
    f = ph.Frame(a, (0, 4), (0, 3.2), box=(0, 0, 2.6, 1.5))
    f.axes("t", "e^{(1 - s)t}", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2, 3], grid=False)
    a.region(np.vstack([f.pts([0], [0]), f.pts(T, G[2.0]), f.pts([4], [0])]), color="accent", k=0.8)
    keep = G[0.5] <= 3.2
    f.curve((T[keep], G[0.5][keep]), color="ink", width=style.CURVE, dash="dashed")
    f.curve((T, G[1.0]), color="ink", width=style.CURVE, dash="dotted")
    f.curve((T, G[2.0]), color="accent", width=style.CURVE)
    a.label(f(1.2, 2.4), "s = 0.5", pos="left", size="small")
    a.label(f(3.3, 1.0), "s = 1", pos="above", size="small")
    a.label(f(1.0, 0.37), "s = 2", pos="above right", size="small", color="accent")
    a.caption = "the weighted $e^{t}$"

    b.view(-1.7, 3.6, -1.9, 2.3)
    b.region([(1.0, -1.6), (2.4, -1.6), (2.4, 1.6), (1.0, 1.6)], color="accent", k=0.85)
    b.path([(1.0, -1.6), (1.0, 1.6)], color="accent", width=style.CTRL, dash="dashed")
    splane(b, -1.4, 2.4, -1.6, 1.6, xticks=[1], xticklabels=[""], yticks=[], zero="")
    cross(b, (1.0, 0.0), 0.12)
    b.label((0.88, -0.12), "1", pos="below left", size="footnotesize", gap=1)
    b.text((1.75, 0.85), "exists", size="small")
    b.caption = "where $F(s)$ exists"
