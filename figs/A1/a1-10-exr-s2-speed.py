"""A1, Chapter 10, fig:mwy-exr-s2-speed (exr:mwy-s2-speed). The speed of S2 over one orbit, from the vis-viva
equation, for the problem on its speeds at pericentre and apocentre.

The orbit is that of the rounded numbers of the chapter: a = 0.125 arcsec = 1037.5 au at 8.3 kpc, e = 0.884,
P = 16.0 yr, pericentre in 2018.33 (gravity2018 timed it at 2018.38). The speed is v^2 = G M (2/r - 1/a) with
G M = 4 pi^2 a^3 / P^2 (au^3/yr^2, the mass 4.36 million suns of these numbers), along the orbit from the apocentre
of 2010.3 to that of 2026.3; the times come from Kepler's equation, t = t_p + P (E - e sin E) / (2 pi), sampled in E
so that the steep peak is fine. At the pericentre, r = a (1 - e) = 120 au and v = 7780 km/s, 2.6 % of the speed of
light; at the apocentre, r = 1955 au and v = 480 km/s. The two speeds are in the ratio (1 + e)/(1 - e) = 16.2, the
inverse ratio of the distances, as the conservation of angular momentum requires. GRAVITY measured 7650 km/s at the
pericentre of 2018 (gravity2018), with their own a, e and distance. The speed is above 3000 km/s for only 1.5 yr of the 16.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_10c import A_S2, D_AU, E_S2, P_S2

A = A_S2 * D_AU                                   # au
E = E_S2
TP = 2018.33
GM = 4 * math.pi ** 2 * A ** 3 / P_S2 ** 2        # au^3/yr^2
KMS = 1.495978707e8 / (365.25 * 86400)            # km/s per au/yr
EE = np.linspace(-math.pi, math.pi, 2001)
T = TP + P_S2 * (EE - E * np.sin(EE)) / (2 * math.pi)
R = A * (1 - E * np.cos(EE))
V = np.sqrt(GM * (2 / R - 1 / A)) * KMS           # km/s
VP, VA = V.max(), V.min()
FAST = T[V > 3000]
assert abs(A - 1037.5) < 0.01 and abs(A * (1 - E) - 120.35) < 0.01 and abs(A * (1 + E) - 1954.65) < 0.01
assert abs(VP - 7784) < 2 and abs(VA - 479) < 1 and abs(VP / VA - (1 + E) / (1 - E)) < 1e-3, (VP, VA)
assert abs(VP / 299792.458 - 0.026) < 0.0005 and abs(FAST.max() - FAST.min() - 1.53) < 0.01, FAST.max() - FAST.min()

ALT = ("A graph of the speed of S2, in thousands of kilometres per second, against the year, over one orbit from "
       "2010.3 to 2026.3. The speed stays below 1000 for most of the orbit, lowest, about 480, at the two ends, at "
       "the apocentre, and rises in a narrow spike to about 7800 at the pericentre in 2018.3, falling back within "
       "months.")


@figure("a1-10-exr-s2-speed", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exr_s2_speed(c):
    f = ph.Frame(c, (2010, 2027), (0, 8.5), box=(0.0, 0.0, 3.5, 1.9))
    f.axes("t", "v", r"\mathrm{yr}", r"10^3\ \mathrm{km/s}", xticks=[2010, 2014, 2018, 2022, 2026],
           yticks=[0, 2, 4, 6, 8], grid=True, over=(0.12, 0.1))
    c.curve(f.pts(T, V / 1000), color="accent")
    c.point(f(TP, VP / 1000), color="accent", r=1.8)
    c.text(f(TP, VP / 1000), "pericentre", pos="right", gap=4, color="accent")
    for t in (T[0], T[-1]):
        c.point(f(t, VA / 1000), color="ink", r=1.6)
    c.text(f(T[0], VA / 1000), "apocentre", pos="above right", gap=3)
    c.text(f(T[-1], VA / 1000), "apocentre", pos="above left", gap=3)
