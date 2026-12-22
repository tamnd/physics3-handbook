"""F2, Chapter 4, fig:dis-area. Probability as an area: the normal density of the simulated readings (centre 9.806
m/s^2, sigma 0.0127 m/s^2) over the histogram of the 10 000 readings of _f2_04 as a density in bins 0.002 m/s^2
wide, with the area from 9.800 to 9.820 m/s^2 shaded. The area under the curve is asserted to be 0.547 and the
fraction of readings in the range 0.545, as the caption says.
"""

import numpy as np

from _f2_04 import ACC, CENTRE, SIG, Phi, gauss, hbar

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LO, HI = 9.800, 9.820
AREA = Phi((HI - CENTRE) / SIG) - Phi((LO - CENTRE) / SIG)
FRAC = float(np.mean((ACC > LO) & (ACC < HI)))
assert round(AREA, 3) == 0.547 and round(FRAC, 3) == 0.545
EDGES = np.round(np.arange(9.75, 9.86 + 1e-9, 0.002), 3)
DENS = np.histogram(ACC, bins=EDGES)[0] / (ACC.size * 0.002)
X0, X1 = 9.76, 9.85

ALT = ("Simulated data. A histogram of acceleration readings from 9.76 m/s^2 to 9.85 m/s^2, drawn as a density in "
       "open bars, with a bell curve over it that peaks near 31 per m/s^2 at 9.806 m/s^2. The region under the curve "
       "between 9.800 m/s^2 and 9.820 m/s^2 is shaded, and a label in it reads 0.547.")


@figure("f2-04-area", size=(WIDE, 2.2), alt=ALT)
def area(c):
    f = ph.Frame(c, (X0, X1), (0, 36), box=(0, 0, 4.0, 2.0))
    f.axes("a", "f", "m/s^2", "(m/s^2)^{-1}", xticks=(9.76, 9.78, 9.80, 9.82, 9.84), yticks=(0, 10, 20, 30),
           xticklabels=("9.76", "9.78", "9.80", "9.82", "9.84"), grid=False, over=0.12)
    xs = np.linspace(LO, HI, 81)
    pts = [f(LO, 0)] + [f(x, gauss(x, CENTRE, SIG)) for x in xs] + [f(HI, 0)]
    c.region(pts, color="accent", k=0.55)
    for k, d in enumerate(DENS):
        lo, hi = max(EDGES[k], X0), min(EDGES[k + 1], X1)
        if d > 0 and hi > lo:
            c.polygon([f(lo, 0), f(hi, 0), f(hi, float(d)), f(lo, float(d))], color="muted", width=style.CTRL)
    f.curve(lambda x: gauss(x, CENTRE, SIG), X0, X1, color="accent", width=style.CURVE)
    c.label(f(9.810, 12), f"{AREA:.3f}", pos="center")
