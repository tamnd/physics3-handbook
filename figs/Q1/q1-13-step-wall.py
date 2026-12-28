"""Q1, Chapter 13, fig:sch-step-wall. (a) An electron with E = 1 eV at a step of U0 = 5 eV at x = 0. Left of the step
k = sqrt(2 m E)/hbar = 5.12 per nm; inside, kappa = sqrt(2 m (U0 - E))/hbar = 2 k. The solution that dies away inside
is exp(-kappa x); continuity of psi and of its slope at 0 gives psi = cos(kx) - (kappa/k) sin(kx) on the left.
(b) An infinite wall at x = 0: psi = sin(kx) on the left, zero at the face and inside, with a corner at the face.
The program checks kappa/k = 2, 1/kappa = 0.098 nm and the continuity of psi and its slope.
"""

import math

from _q1_01 import H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a step of potential energy, low on the left and high on the right of x equals 0, drawn "
       "as a grey area. A solid wave oscillates on the left and joins smoothly, without a corner, a curve that decays "
       "to zero on the right inside the step. Panel b: a wall at x equals 0, drawn as a hatched grey block on the "
       "right. A solid sine wave on the left reaches zero at the face of the wall with a sloping line, and is zero "
       "inside the wall, so the graph has a corner at the face.")

HBAR = H / (2 * math.pi)
ME, EV = 9.1093837015e-31, 1.602176634e-19
K = math.sqrt(2 * ME * 1.0 * EV) / HBAR * 1e-9          # per nm
KAP = math.sqrt(2 * ME * 4.0 * EV) / HBAR * 1e-9        # per nm
assert abs(KAP / K - 2) < 1e-12 and f"{1 / KAP:.3f}" == "0.098" and f"{K:.2f}" == "5.12"


def left(x):
    return math.cos(K * x) - KAP / K * math.sin(K * x)


def right(x):
    return math.exp(-KAP * x)


D = 1e-7
assert abs(left(0) - right(0)) < 1e-12
assert abs((left(D) - left(-D)) / (2 * D) - (right(D) - right(-D)) / (2 * D)) < 1e-5
AMP = math.sqrt(1 + (KAP / K) ** 2)


@figure("q1-13-step-wall", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def step_wall(a, b):
    g = ph.Frame(a, (-1.2, 0.6), (-1.45, 1.15), box=(0, 0, 2.2, 1.7))
    a.path([g(0, -1.45), g(0.6, -1.45), g(0.6, 1.15), g(0, 1.15)], color=None, closed=True, fill="light")
    g.axes("x", r"\psi", "nm", None, xticks=(-1.2, -0.8, -0.4, 0, 0.4), yticks=(), grid=False, xat=-1.45, yat=-1.2)
    a.path([g(-1.2, 0), g(0.6, 0)], color="muted", width=style.CTRL)
    g.curve(lambda x: left(x) / AMP, -1.2, 0, color="accent", width=style.CURVE, n=300)
    g.curve(lambda x: right(x) / AMP, 0, 0.6, color="accent", width=style.CURVE, n=200)
    a.label(g(0.3, 0.8), r"U_0", pos="center", size="footnotesize")
    a.caption = "a step of finite height"
    h = ph.Frame(b, (-1.2, 0.6), (-1.45, 1.15), box=(0, 0, 2.2, 1.7))
    b.path([h(0, -1.45), h(0.6, -1.45), h(0.6, 1.15), h(0, 1.15)], color="ink", width=style.VECTOR, closed=True,
           fill="light")
    sl = h.kx / h.ky                                    # a slope of 45 degrees on the page
    for i in range(14):
        y0 = -1.45 - 0.6 * sl + 0.27 * (i + 1)
        xa, xb = max(0.0, (-1.45 - y0) / sl), min(0.6, (1.15 - y0) / sl)
        if xb > xa:
            b.path([h(xa, y0 + sl * xa), h(xb, y0 + sl * xb)], color="muted", width=style.CTRL)
    h.axes("x", r"\psi", "nm", None, xticks=(-1.2, -0.8, -0.4, 0, 0.4), yticks=(), grid=False, xat=-1.45, yat=-1.2)
    b.path([h(-1.2, 0), h(0, 0)], color="muted", width=style.CTRL)
    h.curve(lambda x: math.sin(K * x), -1.2, 0, color="accent", width=style.CURVE, n=300)
    h.curve(lambda x: 0.0, 0, 0.6, color="accent", width=style.CURVE, n=2)
    b.text(h(0.3, 0.8), "wall", pos="center", size="footnotesize")
    b.caption = "an infinite wall"
