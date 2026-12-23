"""F4, Chapter 2, fig:ctr-exr-glass. The index of a model glass with two narrow lines.

n^2 = 1 + 1.25 lambda^2/(lambda^2 - 0.01) + lambda^2/(lambda^2 - 100), lambda in um, from exr:ctr-glass-lines: the
ultraviolet line at 0.10 um and the infrared line at 10.0 um, both off the plot. n (ink) against log10 lambda from
0.2 um to 5 um, with the visible, 0.38 um to 0.75 um, shaded. n is 1.633 at 0.2 um, 1.527001 at 0.400 um, 1.507023
at 0.700 um and 1.385 at 5 um (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def index(lam):
    l2 = lam * lam
    return np.sqrt(1 + 1.25 * l2 / (l2 - 0.01) + l2 / (l2 - 100.0))


assert round(float(index(0.2)), 3) == 1.633 and round(float(index(5.0)), 3) == 1.385
assert round(float(index(0.4)), 6) == 1.527001 and round(float(index(0.7)), 6) == 1.507023
LO, HI = math.log10(0.2), math.log10(5.0)
X = np.linspace(LO, HI, 600)
N = index(10 ** X)
assert np.all(np.diff(N) < 0)
VIS = (math.log10(0.38), math.log10(0.75))

ALT = ("A graph of the index against the wavelength on a logarithmic scale from 0.2 to 5 micrometres, with the "
       "visible shaded. The index falls from about 1.63 at 0.2 micrometres, flattens near 1.5 across the visible "
       "and the near infrared, and drops faster again toward 1.39 at 5 micrometres.")


@figure("f4-02-exr-glass", size=(WIDE, 1.9), alt=ALT)
def exr_glass(a):
    f = ph.Frame(a, (LO, HI), (1.35, 1.65), box=(0, 0, 3.2, 1.8))
    a.region([f(VIS[0], 1.35), f(VIS[1], 1.35), f(VIS[1], 1.65), f(VIS[0], 1.65)], color="muted", k=0.8)
    f.axes("\\lambda\\;(\\mu\\mathrm{m})", "n", "", "", xticks=[LO, math.log10(0.5), 0, math.log10(2), HI],
           xticklabels=["0.2", "0.5", "1", "2", "5"], yticks=[1.4, 1.5, 1.6], grid=False)
    f.curve((X, N), color="ink", width=style.CURVE)
