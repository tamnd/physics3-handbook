"""F4, Chapter 3, fig:ftr-scaling. A pulse played twice as fast has a spectrum twice as wide.

(a) f(t) = e^(-t^2/2 sigma^2) (ink) and f(2t) (accent) against t/sigma from -3 to 3. (b) Their transforms divided by
sigma sqrt(2 pi): e^(-x^2/2) (ink) and (1/2) e^(-x^2/8) (accent), x = sigma omega, from -5 to 5 (eq:ftr-scaling; a
trapezoid sum of the transform of f(2t) at x = 1.5 agrees to 1e-9, asserted). The dots mark where each has fallen
to e^(-1/2) = 0.607 of its peak: (1, 0.607) and (2, 0.303).
"""

import math

import numpy as np
from _f4_03 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = np.linspace(-12, 12, 24001)
NUM = np.trapezoid(gauss(2 * T) * np.cos(1.5 * T), T) / math.sqrt(2 * math.pi)
assert abs(NUM - 0.5 * math.exp(-1.5 ** 2 / 8)) < 1e-9
P1, P2 = math.exp(-0.5), 0.5 * math.exp(-0.5)
assert round(P1, 3) == 0.607 and round(P2, 3) == 0.303

ALT = ("(a) Two bell-shaped pulses of height 1 centred at 0: a dark one, and a narrower coloured one of half the "
       "width. (b) Their spectra: a dark bell of height 1 and a coloured bell of height one half that is twice as "
       "wide. A dot on each curve marks where it has fallen to about 0.6 of its peak, at 1 and at 2.")


@figure("f4-03-scaling", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def scaling(a, b):
    f = ph.Frame(a, (-3, 3), (0, 1.1), box=(0, 0, 2.6, 1.6))
    f.axes("t/\\sigma", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    t = np.linspace(-3, 3, 601)
    f.curve((t, gauss(t)), color="ink", width=style.CURVE)
    f.curve((t, gauss(2 * t)), color="accent", width=style.CURVE)
    a.caption = "f(t)\\ \\text{and}\\ f(2t)"

    g = ph.Frame(b, (-5, 5), (0, 1.1), box=(0, 0, 2.6, 1.6))
    g.axes("\\sigma\\omega", "", xticks=[-4, -2, 0, 1, 2, 4], yticks=[0, 0.5, 1], grid=False)
    x = np.linspace(-5, 5, 1001)
    g.curve((x, gauss(x)), color="ink", width=style.CURVE)
    g.curve((x, 0.5 * gauss(x / 2)), color="accent", width=style.CURVE)
    g.point(1.0, P1, r=1.8)
    g.point(2.0, P2, r=1.8)
    b.caption = "their transforms"
