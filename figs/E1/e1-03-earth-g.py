"""E1, Chapter 3, fig:gau-earth-g. Gauss's law for gravity: the field g at distance r from the centre of the Earth,
as a fraction of its value at the surface, from the mass inside the sphere of radius r only. For a uniform Earth
g grows in proportion to r inside and falls as 1/r^2 outside. For an Earth with a dense core (radius 3480 km, mass
1.94e24 kg, the rest of the 5.972e24 kg spread evenly in the mantle) g is largest at the top of the core, 10.7 m/s^2
(assert). In the mantle it dips to 0.947 of the surface value near r = 0.78 R_E (assert) and rises
again to the surface value at the surface. Outside, both give GM/r^2: the outside cannot tell them apart."""

import numpy as np
from _e1_03 import GRAV, Frame

from phb.figlib import WIDE, figure, style

M, RE = 5.972e24, 6.371e6
MC, RC = 1.94e24, 3.480e6
RHO_C = MC / (4 / 3 * np.pi * RC**3)
RHO_M = (M - MC) / (4 / 3 * np.pi * (RE**3 - RC**3))
G0 = GRAV * M / RE**2


def menc(r):
    """The mass inside radius r (m) of the two-layer Earth."""
    if r <= RC:
        return 4 / 3 * np.pi * RHO_C * r**3
    if r <= RE:
        return MC + 4 / 3 * np.pi * RHO_M * (r**3 - RC**3)
    return M


XS = np.linspace(0.002, 3, 600)
UNI = np.where(XS < 1, XS, 1 / XS**2)
TWO = np.array([GRAV * menc(x * RE) / (x * RE) ** 2 for x in XS]) / G0
assert abs(GRAV * MC / RC**2 - 10.7) < 0.05 and abs(G0 - 9.82) < 0.01
assert RHO_C > 2.4 * RHO_M
MANTLE = (XS > RC / RE) & (XS < 1)
GMIN = TWO[MANTLE].min()
assert abs(GMIN - 0.947) < 0.002 and abs(XS[MANTLE][np.argmin(TWO[MANTLE])] - 0.78) < 0.01

ALT = ("A graph of the strength of gravity against the distance from the centre of the Earth, in Earth radii from 0 "
       "to 3. For a uniform Earth gravity grows in a straight line to its surface value and then falls as one over "
       "r squared. For an Earth with a dense core it grows fast in the core, reaches about 1.09 times the surface "
       "value at the top of the core, falls a little in the mantle to about 0.95 of the surface value, rises again to "
       "the surface value at the surface, and then follows the same curve outside.")


@figure("e1-03-earth-g", size=(WIDE, 2.4), alt=ALT)
def earth(c):
    f = Frame(c, (0, 3.0), (0, 1.2), (0, 0, 4.4, 2.5))
    f.axes(r"r/R_\oplus", r"g/g_0", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0, 0.25, 0.5, 0.75, 1))
    for x, top in ((RC / RE, GRAV * MC / RC**2 / G0), (1.0, 1.0)):   # the boundaries, above the words
        c.path([f(x, 0.14), f(x, top)], color="muted", width=style.CTRL, dash="dashed")
    f.curve(XS, UNI, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(XS, TWO, color="accent")
    c.text(f(RC / RE / 2, 0.06), "core", pos="center", color="mutedtext")
    c.text(f((1 + RC / RE) / 2, 0.06), "mantle", pos="center", color="mutedtext")
    c.path([f(1.5, 1.1), f(1.7, 1.1)], color="ink", width=style.VECTOR, dash="dashed")   # a legend for the dashed line
    c.text(f(1.72, 1.1), "uniform Earth", pos="right", color="ink", halo=True)
    c.text(f(RC / RE, 1.09), "dense core", pos="above", color="accent", gap=7)
    c.label(f(1.8, 1 / 1.8**2), r"\frac{GM}{r^2}", pos="above right")
