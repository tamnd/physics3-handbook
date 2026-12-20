"""M1, Chapter 12, fig:binet-substitution. The orbit equation in u = 1/r is the equation of a shifted oscillator.

(a) u(theta) = (1 + e cos theta) / p for e = 0.5 and p = 1: a cosine of period 2 pi in theta about the mean value
1/p, the solution of u'' + u = 1/p. (b) The same orbit in the plane, r = p / (1 + e cos theta): u is largest
(r least) at theta = 0, the periapsis, and least at theta = pi, the apoapsis. The program checks u'' + u = 1/p by
finite differences.
"""

import math

import numpy as np
from _m1_12 import conic

from phb.figlib import figure, style

P, E = 1.0, 0.5
TH = np.linspace(0, 2 * math.pi, 401)
U = (1 + E * np.cos(TH)) / P
h = TH[1] - TH[0]
assert np.allclose((U[2:] - 2 * U[1:-1] + U[:-2]) / h ** 2 + U[1:-1], 1 / P, atol=1e-4)

ALT = ("Two panels. Left: a graph of u against theta from 0 to 2 pi, a cosine wave about a dashed line at 1/p, "
       "highest at theta = 0 and 2 pi and lowest at pi. Right: the matching ellipse with its focus at the origin, the "
       "closest point on the right at theta = 0 and the farthest on the left at theta = pi.")


@figure("m1-12-binet-substitution", size=(4.7, 2.0), panels=2, share=False, ratios=(1.25, 1), alt=ALT)
def binet(pa, pb):
    pa.aspect = "auto"
    pa.view(-0.4, 7.1, -0.25, 1.85)
    pa.axes(0, 6.6, 0, 1.6, xlabel=r"\theta", ylabel="u", xticks=(math.pi, 2 * math.pi), xticklabels=(r"\pi", r"2\pi"),
            yticks=(1.0,), yticklabels=(r"1/p",), over=0.15)
    pa.segment((0, 1), (2 * math.pi, 1), color="muted", width=style.CONSTR, dash="dashed")
    pa.path(np.column_stack([TH, U]), color="accent", width=style.CURVE)
    pa.brace((2 * math.pi + 0.1, 1.5), (2 * math.pi + 0.1, 1.0), label=r"e/p", amplitude=3.0)
    pa.caption = "$u = (1 + e\\cos\\theta)/p$"
    pb.path(conic(P, E), color="accent", width=style.CURVE)
    pb.point((0, 0), r=2.4)
    pb.segment((-P / (1 - E), 0), (P / (1 + E), 0), color="muted", width=style.CONSTR)
    pb.point((P / (1 + E), 0), r=1.8)
    pb.label((P / (1 + E), 0), r"\theta=0", pos="right", size="footnotesize")
    pb.point((-P / (1 - E), 0), r=1.8)
    pb.label((-P / (1 - E), 0), r"\theta=\pi", pos="left", size="footnotesize")
    pb.segment((0, 0), (0, P), color="muted", width=style.CONSTR, dash="dashed")
    pb.label((0, P / 2), "p", pos="right", size="footnotesize")
    pb.caption = "the orbit"
