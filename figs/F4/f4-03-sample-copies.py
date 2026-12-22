"""F4, Chapter 3, fig:ftr-sample-copies. The copies of the spectrum of a sampled Gaussian pulse.

The right side of eq:ftr-copies divided by sigma sqrt(2 pi), sum over m of e^(-(x - m X_s)^2/2) with x = omega sigma
and X_s = omega_s sigma = 2 pi sigma/T_s, against x from -10 to 10. (a) T_s = sigma, X_s = 2 pi: the copies (thin
ink), their sum (accent) and the true spectrum e^(-x^2/2) (dashed); between the marks at +-pi the sum differs from
the true spectrum by less than 0.012 (asserted, the copies meet at e^(-pi^2/2) = 0.0072 each). (b) T_s = 2 sigma,
X_s = pi: the copies overlap, and at the marks +-pi/2 the sum is 0.58 where the true spectrum is 0.29 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(-10, 10, 2001)


def copies(xs):
    ms = range(-8, 9)
    return [np.exp(-(X - m * xs) ** 2 / 2) for m in ms], sum(np.exp(-(X - m * xs) ** 2 / 2) for m in ms)


_, S1 = copies(2 * math.pi)
band = abs(X) <= math.pi
assert np.max(abs(S1 - np.exp(-X ** 2 / 2))[band]) < 0.012
_, S2 = copies(math.pi)
i = np.argmin(abs(X - math.pi / 2))
assert round(float(S2[i]), 2) == 0.58 and round(math.exp(-(math.pi / 2) ** 2 / 2), 2) == 0.29

ALT = ("Two graphs against the angular frequency times sigma, from minus 10 to 10. (a) Thin bells of height 1 sit "
       "about 6.3 apart and hardly touch; a coloured curve over them follows the dashed true spectrum between two "
       "marks at minus and plus pi. (b) The thin bells sit about 3.1 apart and overlap, so the coloured sum stays "
       "near 0.6 or above and rises above the dashed true spectrum near the marks at minus and plus pi over 2.")


def panel(c, xs, cap):
    cs, s = copies(xs)
    f = ph.Frame(c, (-10, 10), (0, 1.15), box=(0, 0, 2.3, 1.6))
    f.axes("\\omega\\sigma", "", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1], grid=False)
    for y in cs:
        f.curve((X, y), color="ink", width=style.CONSTR)
    f.curve((X, np.exp(-X ** 2 / 2)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((X, s), color="accent", width=style.CURVE)
    for sg in (-1, 1):
        c.path([f(sg * xs / 2, 0.0), f(sg * xs / 2, 1.12)], color="muted", width=style.CONSTR, dash="dotted")
    c.caption = cap


@figure("f4-03-sample-copies", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def sample_copies(a, b):
    panel(a, 2 * math.pi, "$T_\\mathrm{s} = \\sigma$")
    panel(b, math.pi, "$T_\\mathrm{s} = 2\\sigma$")
