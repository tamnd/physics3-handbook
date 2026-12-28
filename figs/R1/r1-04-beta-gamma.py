"""R1, Chapter 4, fig:lrt-beta-gamma and sec:lrt-matrix. The two entries of the matrix of a boost (eq:lrt-matrix).

(a) gamma and beta gamma against beta up to 0.97, with the line beta dashed and the line beta = 1 dashed. Dots at
beta = 0.6, where gamma = 1.25 and beta gamma = 0.75.
(b) Each boost as the point (beta gamma, gamma) on the hyperbola gamma^2 - (beta gamma)^2 = 1, with dots at beta = 0,
0.6, 0.8 and 0.9; the dashed line gamma = beta gamma is the asymptote.
"""

import math

from _r1_02 import gamma

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DOTS = (0.0, 0.6, 0.8, 0.9)
assert f"{gamma(0.6):.2f}" == "1.25" and f"{0.6 * gamma(0.6):.2f}" == "0.75"
for b in DOTS:
    assert abs(gamma(b) ** 2 - (b * gamma(b)) ** 2 - 1) < 1e-12

ALT = ("Two graphs side by side. The first shows gamma and beta gamma against beta from 0 to 1. Gamma starts at 1 "
       "and stays near it at small beta. Beta gamma starts at 0 and follows the dashed line beta at small beta. Both "
       "rise without limit toward a dashed vertical line at beta equal to 1. Dots at beta 0.6 mark gamma 1.25 and "
       "beta gamma 0.75. The second graph shows gamma against beta gamma: the curve gamma squared minus beta gamma "
       "squared equals 1, which starts at 1 and bends toward the dashed line gamma equal to beta gamma. Dots on it "
       "mark beta 0, 0.6, 0.8 and 0.9.")


@figure("r1-04-beta-gamma", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def beta_gamma(a, b):
    f = ph.Frame(a, (0, 1), (0, 4), box=(0, 0, 2.2, 1.8))
    f.axes(r"\beta", "", "", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 1, 2, 3, 4])
    a.path([f(1.0, 0.0), f(1.0, 4.0)], color="muted", width=style.CONSTR, dash="dashed")
    a.path([f(0.0, 0.0), f(1.0, 1.0)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(gamma, 0, 0.968, color="accent", n=300)
    f.curve(lambda x: x * gamma(x), 0, 0.97, color="ink", width=style.CURVE, n=300)
    f.point(0.6, gamma(0.6), color="accent", r=2.2)
    a.label(f(0.6, gamma(0.6)), "1.25", pos="above left", gap=3)
    f.point(0.6, 0.6 * gamma(0.6), color="ink", r=2.2)
    a.label(f(0.6, 0.6 * gamma(0.6)), "0.75", pos="below right", gap=3)
    a.label(f(0.25, gamma(0.25)), r"\gamma", pos="above", color="accent", gap=3)
    a.label(f(0.86, 0.86 * gamma(0.86)), r"\beta\gamma", pos="right", gap=4)
    a.label(f(0.9, 0.9), r"\beta", pos="below right", color="muted", gap=2)
    a.caption = "the two entries"
    g = ph.Frame(b, (0, 2.5), (0, 3), box=(0, 0, 2.2, 1.8))
    g.axes(r"\beta\gamma", r"\gamma", "", "", xticks=[0, 1, 2], yticks=[0, 1, 2, 3])
    b.path([g(0.0, 0.0), g(2.5, 2.5)], color="muted", width=style.CONSTR, dash="dashed")
    g.curve(lambda u: math.sqrt(1 + u * u), 0, 2.5, color="accent", n=200)
    for beta in DOTS:
        u, v = beta * gamma(beta), gamma(beta)
        g.point(u, v, color="accent", r=2.2)
        b.label(g(u, v), r"\beta = " + (f"{beta:.1f}" if beta else "0"), pos="above left", gap=3)
    b.caption = "one point for each boost"
