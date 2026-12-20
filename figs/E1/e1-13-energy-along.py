"""E1, Chapter 13, fig:emw-energy-along. Where the energy of a sine wave is, at one moment.

E_x = E0 cos(kz) over two wavelengths. u_E = eps0 E^2/2 and u_B = B^2/(2 mu0) are equal (B = E/c), both
(eps0 E0^2/2) cos^2(kz). The total u = eps0 E0^2 cos^2(kz) has the mean eps0 E0^2/2 over a wavelength.
Energies are in units of eps0 E0^2.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from _e1_13 import C, EPS0, MU0

E0 = 1.0
u_e = lambda e: EPS0 * e ** 2 / 2               # noqa: E731
u_b = lambda b: b ** 2 / (2 * MU0)              # noqa: E731
zs = np.linspace(0, 2, 401)
ex = E0 * np.cos(2 * math.pi * zs)
assert np.allclose(u_e(ex), u_b(ex / C), rtol=1e-9)
assert abs(np.mean((u_e(ex) + u_b(ex / C))[:-1]) / (EPS0 * E0 ** 2) - 0.5) < 1e-9

XT = (0, 0.5, 1, 1.5, 2)
XL = ("0", "\\lambda/2", "\\lambda", "3\\lambda/2", "2\\lambda")
BOX = (0, 0, 7.0, 1.6)

ALT = ("Three graphs, one above the other, against z over two wavelengths. The first shows the field E x as a cosine "
       "between minus E 0 and E 0. The second shows the electric and the magnetic energy per volume, two curves that "
       "lie on top of each other, each a cosine squared between 0 and one half. The third shows the total energy "
       "per volume, a cosine squared between 0 and 1, with a dashed line at one half for its mean. The energy is "
       "zero where the field is zero.")


@figure("e1-13-energy-along", size=(FULL, 3.4), panels=3, cols=1, aspect="auto", alt=ALT)
def energy_along(a, b, c):
    fa = ph.Frame(a, (0, 2), (-1.1, 1.1), box=(0, -1.0, 7.0, 1.0))
    fa.axes("z", "E_x", xticks=XT, xticklabels=("",) + XL[1:], yticks=(-1, 0, 1), yticklabels=("-E_0", "0", "E_0"),
            xat=0)
    fa.curve((zs, ex), color="ink")
    a.caption = "the field"
    fb = ph.Frame(b, (0, 2), (0, 0.55), box=BOX)
    fb.axes("z", "u/(\\varepsilon_0E_0^2)", xticks=XT, xticklabels=XL, yticks=(0, 0.5))
    fb.curve((zs, u_e(ex) / (EPS0 * E0 ** 2)), color="ink", label="u_E", at=0.06, pos="right")
    fb.curve((zs, u_b(ex / C) / (EPS0 * E0 ** 2)), color="accent", dash="dashed", label="u_B", at=0.44,
             pos="right")
    b.caption = "the two parts"
    fc = ph.Frame(c, (0, 2), (0, 1.1), box=BOX)
    fc.axes("z", "u/(\\varepsilon_0E_0^2)", xticks=XT, xticklabels=XL, yticks=(0, 0.5, 1))
    fc.curve((zs, (u_e(ex) + u_b(ex / C)) / (EPS0 * E0 ** 2)), color="ink", label="u", at=0.06, pos="right")
    a0, a1 = fc(0, 0.5), fc(2, 0.5)
    c.segment(a0, a1, color="muted", width=style.VECTOR, dash="dashed")
    c.caption = "the total and its mean"
