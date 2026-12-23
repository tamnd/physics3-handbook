"""F4, Chapter 6, fig:pde-exr-cold-snap. A cold snap goes down into the ground (exr:pde-cold-snap).

The ground at 5 C everywhere, and from t = 0 the surface held at -5 C, with D = 5e-7 m^2/s:
T = -5 C + (10 K) erf(z / (2 sqrt(D t))). The profiles after 1 day, 1 week and 4 weeks (the last accent), and the
depth of 0 C, 2 erfinv(1/2) sqrt(D t) = 0.19826, 0.52454 and 1.04909 m (dots, asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D = 5e-7
TIMES = (1.0, 7.0, 28.0)
NAMES = ("1 day", "1 week", "4 weeks")
Z = np.linspace(0, 2.0, 401)
ERF = np.vectorize(math.erf)


def erfinv(y, lo=0.0, hi=3.0):
    for _ in range(80):
        lo, hi = ((lo + hi) / 2, hi) if math.erf((lo + hi) / 2) < y else (lo, (lo + hi) / 2)
    return (lo + hi) / 2


S = erfinv(0.5)
ZERO = [2 * S * math.sqrt(D * t * 86400) for t in TIMES]
assert round(S, 6) == 0.476936 and [round(z, 5) for z in ZERO] == [0.19826, 0.52454, 1.04909]

ALT = ("The temperature in the ground against the depth from 0 to 2 metres. Three curves start at minus 5 degrees at "
       "the surface and rise to plus 5 degrees further down: after 1 day the rise is over within about half a "
       "metre, after 1 week within about 1.5 metres, and after 4 weeks (highlighted) it is still going on at 2 "
       "metres. A dot on each curve marks where it crosses 0 degrees: at about 0.2, 0.5 and 1.05 metres.")


@figure("f4-06-exr-cold-snap", size=(FULL, 2.0), alt=ALT)
def exr_cold_snap(c):
    f = ph.Frame(c, (0, 2.0), (-6, 6), box=(0, 0, 3.8, 1.6))
    f.axes("z", "T", "m", "°C", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-5, 0, 5], grid=False)
    c.path([f(0, 0), f(2.0, 0)], color="muted", width=style.CTRL, dash="dotted")
    for k, t in enumerate(TIMES):
        col, w = ("accent", style.CURVE) if k == 2 else ("ink", style.VECTOR)
        f.curve((Z, -5 + 10 * ERF(Z / (2 * math.sqrt(D * t * 86400)))), color=col, width=w)
        f.point(ZERO[k], 0.0, r=1.7, color=col)
    c.text(f(0.32, 3.6), NAMES[0], pos="left", size="small", gap=3)
    c.text(f(0.95, 3.6), NAMES[1], pos="left", size="small", gap=3)
    c.text(f(1.55, 1.6), NAMES[2], pos="right", size="small", gap=4, color="accent")
