"""F3, Chapter 2, fig:ser-misc-more-terms. More terms of a series outside its radius make it worse (mis:ser-more-terms).

The partial sums S_N = sum of (-1)^(n+1) x^n/n for n = 1 to N, N = 1 to 12, of the series of ln(1 + x). At x = 0.5
(dots, solid) they settle on ln 1.5 = 0.405, within 0.0003 at N = 12. At x = 1.5 (open circles, dashed) they are 1.5,
0.375, 1.5, 0.234, 1.753, ... and swing wider at each step, to 5.46 and -5.35 at N = 11 and 12 (asserted). The accent
line is ln 2.5 = 0.916, the value the series misses; the thin grey line is ln 1.5.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

N = np.arange(1, 13)


def partial(x):
    return np.cumsum([(-1) ** (n + 1) * x ** n / n for n in N])


S1, S2 = partial(0.5), partial(1.5)
assert np.allclose(np.round(S2[:5], 3), (1.5, 0.375, 1.5, 0.234, 1.753), atol=1e-9)
assert round(S2[10], 2) == 5.46 and round(S2[11], 2) == -5.35
assert np.all(np.diff(1.5 ** N / N)[2:] > 0)                    # the terms grow from n = 3 on
assert abs(S1[-1] - math.log(1.5)) < 3e-4
assert round(math.log(2.5), 3) == 0.916 and round(math.log(1.5), 3) == 0.405

ALT = ("A graph of the partial sums of the series of the logarithm of 1 plus x against the number of terms N from 1 "
       "to 12, with the vertical axis from minus 6 to 6. For x = 0.5, dots joined by a solid line start at 0.5 and "
       "settle at once on the thin grey line of ln 1.5 = 0.405. For x = 1.5, open circles joined by a dashed line "
       "zigzag: 1.5, 0.375, 1.5, 0.234, 1.753, and then ever wider, up to 5.46 and down to minus 5.35 at N = 12. A "
       "horizontal line in the accent colour marks ln 2.5 = 0.916, which the zigzag never approaches.")


@figure("f3-02-misc-more-terms", size=(4.2, 2.8), alt=ALT)
def more(c):
    f = ph.Frame(c, (0, 12.5), (-6, 6), box=(0, 0, 3.6, 2.6))
    f.axes("N", "S_N", xticks=list(range(1, 13)), yticks=[-6, -4, -2, 0, 2, 4, 6], xat=-6, over=0.25)
    c.segment(f(0, math.log(1.5)), f(12.5, math.log(1.5)), color="muted", width=style.CONSTR)
    c.segment(f(0, math.log(2.5)), f(12.5, math.log(2.5)), color="accent", width=style.VECTOR)
    c.label(f(12.5, math.log(2.5)), "\\ln 2.5", pos="above right", color="accent", gap=1)
    c.label(f(12.5, math.log(1.5)), "\\ln 1.5", pos="below right", color="mutedtext", gap=1)
    f.curve((N, S2), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((N, S1), color="ink", width=style.VECTOR)
    for n, s in zip(N, S2, strict=True):
        f.point(n, s, hollow=True, r=2.0)
    for n, s in zip(N, S1, strict=True):
        f.point(n, s, r=1.8)
    c.label(f(9, S2[8]), "x = 1.5", pos="above", gap=4)
    c.label(f(3, S1[2]), "x = 0.5", pos="below", gap=6)
