"""F6, Chapter 3, fig:nlf-slices. The chi-square of the simulated decay along each parameter, the other held at its
best value.

(a) Along A, with tau = 0.8003 s: the model is a straight line in A, and the chi-square is a parabola (solid); the
dashed parabola of the same curvature at the minimum lies on it. (b) Along tau, with A = 0.9996: near the minimum the
two agree, but away from it the chi-square levels off, toward 8880 as tau goes to 0 and toward 46800 as tau grows,
where a parabola keeps rising.
"""
import numpy as np

from _f6_03 import DECAY_Y, PD, T, U, chi2, decay

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C0 = chi2(decay, T, DECAY_Y, U, PD)


def along(j):
    def f(v):
        p = np.array(PD, float)
        p[j] = v
        return chi2(decay, T, DECAY_Y, U, p)
    return f


def curvature(j, h):
    f = along(j)
    return (f(PD[j] + h) - 2 * C0 + f(PD[j] - h)) / h**2


KA, KT = curvature(0, 1e-4), curvature(1, 1e-4)
ZERO = float(np.sum((DECAY_Y / U) ** 2))                    # tau -> 0: the model is 0 after t = 0
FLAT = float(np.sum(((DECAY_Y - PD[0]) / U) ** 2))          # tau -> infinity: the model is A everywhere
assert round(ZERO - (DECAY_Y[0] / U) ** 2 + ((DECAY_Y[0] - PD[0]) / U) ** 2, -2) == 8900 and round(FLAT, -2) == 46800
assert abs(along(0)(1.1) - (C0 + KA / 2 * (1.1 - PD[0]) ** 2)) < 1e-6 * C0

ALT = ("Two graphs of the chi-square. (a) Against A from 0.9 to 1.1: a U-shaped curve with its bottom near 33 at "
       "A = 1, and a dashed curve that lies exactly on it. (b) Against tau from 0 to 4 s: a narrow dip to 33 at "
       "0.8 s; to the left the curve rises steeply to about 8900 at the edge, and to the right it climbs more "
       "slowly and bends over, while a dashed parabola through the same dip rises steeply on both sides and leaves "
       "the graph.")


@figure("f6-03-slices", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def slices(a, b):
    f = ph.Frame(a, (0.9, 1.1), (0, 160), box=(0, 0, 2.3, 1.7))
    f.axes("A", "\\chi^2", "", "", xticks=[0.9, 1.0, 1.1], yticks=[0, 40, 80, 120, 160], grid=False, over=0.1)
    f.curve(along(0), color="accent")
    f.curve(lambda v: C0 + KA / 2 * (v - PD[0]) ** 2, color="ink", dash="dashed", width=style.VECTOR)
    a.caption = "along \\(A\\)"
    g = ph.Frame(b, (0, 4), (0, 16000), box=(0, 0, 2.3, 1.7))
    g.axes("\\tau", "\\chi^2", "s", "", xticks=[0, 1, 2, 3, 4], yticks=[0, 4000, 8000, 12000, 16000], grid=False,
           over=0.1)
    g.curve(along(1), 0.02, 4, color="accent", n=600)
    lo, hi = PD[1] - (16000 - C0) ** 0.5 / (KT / 2) ** 0.5, PD[1] + (16000 - C0) ** 0.5 / (KT / 2) ** 0.5
    g.curve(lambda v: C0 + KT / 2 * (v - PD[1]) ** 2, max(lo, 0), hi, color="ink", dash="dashed",
            width=style.VECTOR)
    b.caption = "along \\(\\tau\\)"
