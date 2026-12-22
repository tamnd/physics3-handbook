"""F4, Chapter 1, fig:anf-exr-field. Two parallel wires with the same charge (exr:anf-two-wires).

Line charges +lambda at z = -a and z = +a, in units of a. The complex potential is -(lambda/(2 pi eps0)) ln(z^2 - a^2),
so the field lines are the curves arg(z^2 - a^2) = gamma: z = +-sqrt(a^2 + rho e^{i gamma}) for rho > 0 and
gamma = (k + 1/2) pi/6, which leave each charge at the angles gamma (twelve from each, arrows outward). The
equipotentials |z^2 - a^2| = 0.5 a^2, a^2 (the figure eight through 0) and 2 a^2 are dashed. The field is zero at
the origin (dot), where Phi' = -(lambda/(2 pi eps0)) 2z/(z^2 - a^2) vanishes (asserted), and the point (0, a) is
marked hollow and labelled ia. The charges are discs of radius 0.13a; the lines start at their edge,
where rho = 2 x 0.13 (|z - a| close to rho/(2a)).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

GAMMAS = [(k + 0.5) * math.pi / 6 for k in range(12)]
for g in GAMMAS:          # each line leaves the charge at +a at the angle gamma
    assert abs(np.sqrt(1 + 1e-6 * np.exp(1j * g)) - 1 - 0.5e-6 * np.exp(1j * g)) < 1e-12
assert -2 * 0j / (0j ** 2 - 1) == 0       # Phi'(0) = 0, in units of lambda/(2 pi eps0 a)
BOX = (-2.6, 2.6, -1.7, 1.7)
RQ = 0.13

ALT = ("Two positive line charges seen end on, side by side on a horizontal line. Field lines leave each charge in "
       "all directions; between the charges they bend away from each other, up or down, and far away all of them "
       "run outward like the lines of one charge. Dashed curves are equipotentials: small ovals round each charge, "
       "a figure eight that crosses itself midway between the charges, and a large oval round both. A dot marks "
       "the point midway between the charges, and a hollow dot, labelled i a, the point above it at the height of "
       "half the distance between the charges.")


@figure("f4-01-exr-field", size=(WIDE, 2.3), alt=ALT)
def exr_field(c):
    c.view(*BOX)
    rho = np.geomspace(2 * RQ, 40.0, 600)
    for g in GAMMAS:
        z = np.sqrt(1 + rho * np.exp(1j * g))
        for s in (1, -1):
            pts = np.stack([(s * z).real, (s * z).imag], 1)
            c.path(pts, color="ink", width=style.VECTOR)
            i = int(np.searchsorted(rho, 1.2))
            c.arrow(pts[i], pts[i + 5], color="ink", width=style.VECTOR)
    for lev in (0.5, 1.0, 2.0):
        for pts in ph.contour(lambda x, y: abs(complex(x, y) ** 2 - 1), BOX, lev, n=200):
            c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    ph.charge(c, (-1.0, 0.0), 1, r=RQ)
    ph.charge(c, (1.0, 0.0), 1, r=RQ)
    c.point((0.0, 0.0), r=2.0, color="accent")
    c.point((0.0, 1.0), r=2.0, hollow=True)
    c.label((0.03, 1.03), "ia", pos="above right")
