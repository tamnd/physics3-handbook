"""A1, Chapter 13, fig:exo-limb. The light curve of a transit with R_p/R_star = 0.1 and b = 0 across a disk of
uniform brightness (dashed) and across a disk darkened toward its edge by eq:str-limb (solid).

eq:str-limb, I/I_c = (2 + 3 cos theta)/5, is the linear law I = 1 - u (1 - mu) with u = 0.6. The curves come from
transit_flux of _a1_13.py. The time runs in hours from the middle, for an orbit with a/R_star = 10 and P = 3 days,
seen edge on: the planet lies at z = (a/R_star) sin(2 pi t / P) from the centre of the star.

Numbers checked below: the uniform floor 1 - k^2 = 0.9900; the darkened middle 1 - 0.01248, deeper than k^2 by 25
percent; both curves are 1 beyond the first and fourth contacts, at 1.26 hours from the middle.
"""

import math

import numpy as np
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

K, AR, P_H, U = 0.1, 10.0, 72.0, 0.6
TS = np.linspace(-2.0, 2.0, 801)
Z = AR * np.abs(np.sin(2 * math.pi * TS / P_H))
UNI = s.transit_flux(Z, K)
LD = s.transit_flux(Z, K, U)
assert abs(UNI[400] - 0.99) < 1e-5 and abs((1 - LD[400]) - 0.01248) < 0.00005, LD[400]
T4 = P_H / (2 * math.pi) * math.asin((1 + K) / AR)
assert abs(T4 - 1.26) < 0.005 and np.all(LD[np.abs(TS) > T4 + 0.01] == 1.0), T4

ALT = ("A graph of the light of a star against the time from the middle of a transit, from minus 2 to 2 hours, "
       "with the light from 0.9845 to 1.002. A dashed curve for a star of uniform brightness falls at 1.3 hours "
       "before the middle to a flat floor at 0.990 and rises again at 1.3 hours after. A solid curve for a star "
       "darker at its edge falls more gently, has no flat floor and is rounded, and reaches 0.9875 in the middle, "
       "below the dashed floor.")


@figure("a1-13-limb", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def limb(c):
    f = ph.Frame(c, (-2.0, 2.0), (0.9845, 1.002), box=(0, 0, 6.0, 3.2))
    f.axes(r"t - t_\mathrm{mid}", "F", "h", "", xticks=[-2, -1, 0, 1, 2], yticks=[0.988, 0.992, 0.996, 1.0],
           yticklabels=["0.988", "0.992", "0.996", "1.000"], grid=False)
    f.curve((TS, UNI), color="muted", width=style.CURVE, dash="dashed")
    f.curve((TS, LD), color="accent")
    c.text(f(0.0, 0.9905), "uniform disk", pos="above", size="footnotesize")
    c.text(f(0.0, 0.9869), "darkened edge", pos="below", size="footnotesize")
