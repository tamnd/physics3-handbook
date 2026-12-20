"""M2, Chapter 2, fig:dmp-log-decrement. The logarithmic decrement from the maxima of a decay.

Q = 8, released from rest, against t/T0. (a) The maxima x_n come at t = n T_d, and each is the fraction
e^(-gamma T_d/2) of the one before. (b) ln(x_n/x0) against n lies on a straight line of slope -Lambda, with
Lambda = gamma T_d/2 = 0.3935, close to pi/Q = 0.3927.
"""

import math

import numpy as np
from _m2_02 import from_rest, omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
Q = 8.0
GAM = W0 / Q
TD = 2 * math.pi / omega_d(W0, GAM)
LAM = GAM * TD / 2
N = np.arange(0, 6)
XN = from_rest(N * TD, W0, GAM)
assert np.allclose(np.log(XN), -LAM * N)
assert round(LAM, 4) == 0.3935 and round(math.pi / Q, 4) == 0.3927

ALT = ("Two graphs. The first shows a damped oscillation over five periods with a dot on each maximum, the first "
       "ones labelled x 1 and x 2, each smaller than the one before by the same factor. The second shows the logarithm "
       "of each maximum against its number n: the dots lie on a straight line that falls by 0.39 for each step.")


@figure("m2-02-log-decrement", size=(FULL, 2.3), panels=2, share=False, ratios=(1.3, 1.0), alt=ALT)
def log_decrement(a, b):
    f = ph.Frame(a, (0, 5.3), (-1.1, 1.1), box=(0, -1.0, 3.6, 1.0))
    f.axes(r"t/T_0", r"x/x_0", xticks=[0, 1, 2, 3, 4, 5], yticks=[-1, 0, 1], xat=0, over=0.15)
    t = np.linspace(0, 5.3, 1000)
    f.curve((t, from_rest(t, W0, GAM)), color="accent", width=style.VECTOR)
    for n, x in zip(N, XN, strict=True):
        f.point(n * TD, x, color="ink", r=1.8)
        if 1 <= n < 3:
            a.label(f(n * TD, x), f"x_{n}", pos="above right")
    a.caption = "the maxima"
    g = ph.Frame(b, (0, 5.3), (-2.2, 0.1), box=(0, 0, 2.6, 2.0))
    g.axes("n", r"\ln(x_n/x_0)", xticks=[0, 1, 2, 3, 4, 5], yticks=[-2, -1, 0], over=0.15)
    g.curve(lambda n: -LAM * n, color="muted", width=style.VECTOR)
    for n, x in zip(N, XN, strict=True):
        g.point(n, math.log(x), color="ink", r=1.8)
    b.label(g(2.8, -LAM * 2.8), r"\text{slope } {-\Lambda}", pos="above right")
    b.caption = r"$\ln x_n$ against $n$"
