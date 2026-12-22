"""F4, Chapter 2, fig:ctr-cos-integral. The integral of cos(kx)/(x^2 + a^2) for a = 1.

(a) The integrand cos(2x)/(x^2 + 1) (accent) inside its envelope +-1/(x^2 + 1) (dashed) for -6 <= x <= 6. (b) The
residue result I(k) = pi e^-|k| (ink) against k from 0 to 3.2, and the trapezoid sums of the integrand from -2000
to 2000 with the step 0.01 at k from 0 to 3 in steps of 0.5 (dots). They agree with pi e^-k to 1e-6 for k >= 0.5,
and at k = 2 both give 0.425168 (asserted); at k = 0 the sum is 3.140593, short of pi by the tails beyond +-2000,
which carry 2/2000.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-2000, 2000, 400001)
KS = np.arange(0, 3.01, 0.5)


def numeric(k):
    y = np.cos(k * X) / (X * X + 1)
    return float(np.sum((y[1:] + y[:-1]) / 2) * (X[1] - X[0]))


SUMS = [numeric(k) for k in KS]
for k, s in zip(KS[1:], SUMS[1:]):
    assert abs(s - math.pi * math.exp(-k)) < 1e-6
assert round(SUMS[4], 6) == round(math.pi * math.exp(-2), 6) == 0.425168
assert round(SUMS[0], 6) == 3.140593 and abs(math.pi - SUMS[0] - 2 / 2000) < 1e-6

ALT = ("(a) A graph from minus 6 to 6 of a coloured wave that swings between two dashed bell-shaped curves, the "
       "envelope above and its mirror below; the swings are tallest near 0 and die away on both sides. (b) A graph "
       "of a dark curve that falls from pi at k equal to 0 toward 0, with seven dots on it at steps of one half.")


@figure("f4-02-cos-integral", size=(FULL, 2.0), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def cos_integral(a, b):
    f = ph.Frame(a, (-6, 6), (-1.1, 1.1), box=(0, 0, 2.9, 1.8))
    f.axes("x", "", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[-1, 0, 1], grid=False, xat=0.0)
    xs = np.linspace(-6, 6, 1201)
    f.curve((xs, 1 / (xs * xs + 1)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((xs, -1 / (xs * xs + 1)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((xs, np.cos(2 * xs) / (xs * xs + 1)), color="accent", width=style.CURVE)
    a.caption = "the integrand for k = 2"

    g = ph.Frame(b, (0, 3.2), (0, 3.5), box=(0, 0, 2.2, 1.8))
    g.axes("k", "I", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3], grid=False)
    ks = np.linspace(0, 3.2, 321)
    g.curve((ks, math.pi * np.exp(-ks)), color="ink", width=style.CURVE)
    for k, s in zip(KS, SUMS):
        g.point(k, s, r=1.8)
    b.caption = "the integral against k"
