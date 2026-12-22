"""F4, Chapter 4, fig:dlt-exr-quadrupole. Three charges that tend to the second derivative of a delta.

(a) The charges q at x = +-d and -2q at 0 of exr:dlt-quadrupole, each a Gaussian pulse of the width 0.05, with
qd^2 = 1: d = 0.5 (ink, dashed; peaks 31.9 and -63.8) and d = 0.25 (ink; peaks 127.7 and -255.3). (b) The limit
qd^2 delta_eps'' for eps = 0.1 (accent): -1/(eps^3 sqrt(2 pi)) = -398.9 at 0 and 178.0 at x = +-sqrt(3) eps (all
asserted).
"""

import math

import numpy as np
from _f4_04 import pulse

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = 0.05
X = np.linspace(-0.8, 0.8, 2401)


def triple(d):
    return (pulse(X - d, W) - 2 * pulse(X, W) + pulse(X + d, W)) / d ** 2


TRIPLES = {d: triple(d) for d in (0.5, 0.25)}
assert round(float(TRIPLES[0.5].max()), 1) == 31.9 and round(float(TRIPLES[0.25].min()), 1) == -255.3
EPS = 0.1
XB = np.linspace(-0.5, 0.5, 1201)
D2 = (XB ** 2 / EPS ** 4 - 1 / EPS ** 2) * pulse(XB, EPS)
assert round(float(D2.min()), 1) == -398.9
assert round(2 / EPS ** 2 * float(pulse(math.sqrt(3) * EPS, EPS)), 1) == 178.0 and float(D2.max()) < 178.1

ALT = ("(a) Two sets of three narrow spikes against x: for the wider spacing, small spikes up at minus 0.5 and 0.5 "
       "and a spike down twice as deep at 0; for the closer spacing, the same pattern four times as tall, with the "
       "spike down reaching about minus 255. (b) One smooth curve: a deep dip to about minus 400 at 0 between two "
       "bumps up of about 178 on either side.")


@figure("f4-04-exr-quadrupole", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def exr_quadrupole(a, b):
    f = ph.Frame(a, (-0.8, 0.8), (-280, 150), box=(0, 0, 2.3, 1.6))
    f.axes("x", "\\rho", xticks=[-0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75],
           xticklabels=["", "-0.5", "", "0", "", "0.5", ""],
           yticks=[-200, -100, 0, 100], grid=False, xat=-280)
    a.path([f(-0.8, 0.0), f(0.8, 0.0)], color="muted", width=style.GRID)
    f.curve((X, TRIPLES[0.5]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((X, TRIPLES[0.25]), color="ink", width=style.CURVE)
    a.caption = "three charges, $qd^2 = 1$"

    g = ph.Frame(b, (-0.5, 0.5), (-420, 220), box=(0, 0, 2.3, 1.6))
    g.axes("x", "qd^2\\,\\delta_\\varepsilon''", xticks=[-0.5, -0.25, 0, 0.25, 0.5],
           xticklabels=["-0.5", "", "0", "", "0.5"], yticks=[-400, -200, 0, 200], grid=False, xat=-420)
    b.path([g(-0.5, 0.0), g(0.5, 0.0)], color="muted", width=style.GRID)
    g.curve((XB, D2), color="accent", width=style.CURVE)
    b.caption = "the limit, $\\varepsilon = 0.1$"
