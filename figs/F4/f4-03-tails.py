"""F4, Chapter 3, fig:ftr-tails. How fast three spectra fall.

On logarithmic axes, against x = nu tau from 0.1 to 20 and from 1e-6 to 1: the rectangle of length tau,
|sinc(pi x)| (ink), which falls as 1/x; the triangle of base 2 tau, sinc^2(pi x) (accent), which falls as 1/x^2; and
the Gaussian with sigma = tau/2, e^(-(pi x)^2/2) (dashed), which drops below 1e-6 at x = 1.6732 (asserted), before
1.7, and is drawn up to that point. Values below 1e-6 are drawn at 1e-6, so the dips at the zeros of the sinc reach
the bottom of the plot. The peaks of the side lobes follow 1/(pi x) and 1/(pi x)^2 to within 2 % beyond x = 5
(asserted).
"""

import math

import numpy as np
from _f4_02 import log_ticks
from _f4_03 import bracket, sinc

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FLOOR = 1e-6
XG = bracket(lambda x: math.exp(-(math.pi * x) ** 2 / 2) - FLOOR, 1.0, 3.0)
assert round(XG, 4) == 1.6732 and XG < 1.7
LX = np.unique(np.concatenate([np.linspace(-1, math.log10(20), 2200), np.log10(np.arange(1, 21))]))
X = 10 ** LX
for k in range(5, 20):
    xp = k + 0.5
    assert abs(abs(sinc(np.array([math.pi * xp]))[0]) * math.pi * xp - 1) < 0.02


def lg(y):
    return np.log10(np.maximum(np.abs(y), FLOOR))


ALT = ("A graph on logarithmic axes, against the frequency from 0.1 to 20 and the value from one millionth to 1. "
       "A dark curve and a coloured curve both start near 1 and fall with sharp dips at each whole number; the "
       "coloured one falls twice as steeply on the log scale. A dashed curve starts with them and plunges to the "
       "bottom before the frequency 2.")


@figure("f4-03-tails", size=(WIDE, 2.2), alt=ALT)
def tails(c):
    f = ph.Frame(c, (-1, math.log10(20)), (-6, 0.2), box=(0, 0, 3.4, 2.2))
    xs, xl = log_ticks(-1, 1)
    ys, yl = log_ticks(-6, 0)
    f.axes("\\nu\\tau", "", xticks=xs, yticks=ys[::2], xticklabels=["0.1", "1", "10"], yticklabels=yl[::2],
           grid=False, xat=-6)
    f.curve((LX, lg(sinc(math.pi * X))), color="ink", width=style.CTRL)
    f.curve((LX, lg(sinc(math.pi * X) ** 2)), color="accent", width=style.CTRL)
    g = X <= XG
    f.curve((LX[g], lg(np.exp(-(math.pi * X[g]) ** 2 / 2))), color="ink", width=style.CURVE, dash="dashed")
