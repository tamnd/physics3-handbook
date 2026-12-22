"""F4, Chapter 4, fig:dlt-cloud. The Laplacian of the rounded 1/r is a narrow bump of fixed volume integral.

The shells -r^2 lap(1/sqrt(r^2 + eps^2)) = 3 eps^2 r^2 (r^2 + eps^2)^(-5/2), whose integral over r from 0 to infinity
is 1, for eps = 1, 0.5 and 0.25 (series1 to series3), against r from 0 to 4. The trapezoid sums reach 1 to 1e-3 by
r = 40 (asserted); the fraction inside r = eps is 2^(-3/2) = 0.354 (asserted), and the peak 0.558/eps sits at
r = eps sqrt(2/3) (asserted).
"""

import math

import numpy as np
from _f4_04 import running

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

EPS = (1.0, 0.5, 0.25)


def shell(r, e):
    return 3 * e * e * r * r * (r * r + e * e) ** -2.5


RB = np.linspace(0, 40, 400001)
for e in EPS:
    run = running(RB, shell(RB, e))
    assert abs(run[-1] - 1) < 1e-3
    assert abs(np.interp(e, RB, run) - 2 ** -1.5) < 1e-6
    rp = e * math.sqrt(2 / 3)
    assert round(shell(rp, e) * e, 3) == 0.558
R = np.linspace(0, 4, 2001)

ALT = ("A graph against r from 0 to 4 of three humps that start at 0, rise to a peak and fall off slowly: the widest "
       "is lowest, with the peak about 0.56 near r equals 0.8, and the narrowest is four times taller, with the peak "
       "near r equals 0.2.")


@figure("f4-04-cloud", size=(WIDE, 1.8), alt=ALT)
def cloud(c):
    f = ph.Frame(c, (0, 4), (0, 2.4), box=(0, 0, 3.6, 1.6))
    f.axes("r", "-r^2\\nabla^2(\\ldots)", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 2], grid=False)
    for i, e in enumerate(EPS):
        f.curve((R, shell(R, e)), color=f"series{i + 1}", width=style.CURVE, dash=style.SERIES_DASH[i])
    for e, x, y in ((1.0, 1.3, 0.62), (0.5, 0.75, 1.2), (0.25, 0.35, 2.2)):
        c.label(f(x, y), f"\\varepsilon = {e:g}", pos="right", size="small")
