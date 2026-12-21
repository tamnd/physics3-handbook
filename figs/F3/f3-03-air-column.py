"""F3, Chapter 3, fig:itg-air-column. The density of the air against the height, and the fraction below each height.

data/F3/ussa1976: the U.S. Standard Atmosphere, 1976, every kilometre from 0 to 86 km. (a) The density with the
trapezoids of the 10 km step of ex:itg-air-column; the trapezoid rule on them gives 11388 kg/m^2 and on all the rows
10367 kg/m^2 (asserted). (b) The fraction of the mass of the column below each height, from the trapezoid rule on the
rows: one half at 5.5 km, 0.74 at 10 km and 0.99 at 30 km (asserted), the numbers of the text.
"""

import numpy as np
from _f3_03 import air, trapezoid

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z, RHO = air()
assert len(Z) == 87 and Z[-1] == 86
COARSE = slice(0, 81, 10)
assert abs(1e3 * trapezoid(Z[COARSE], RHO[COARSE]) - 11388) < 0.5
TOTAL = 1e3 * trapezoid(Z, RHO)
assert abs(TOTAL - 10367) < 0.5
CUM = np.concatenate([[0.0], np.cumsum(1e3 * (Z[1:] - Z[:-1]) * (RHO[1:] + RHO[:-1]) / 2)]) / TOTAL
HALF = float(np.interp(0.5, CUM, Z))
assert abs(HALF - 5.5) < 0.05 and abs(CUM[10] - 0.74) < 0.005 and abs(CUM[30] - 0.99) < 0.005

ALT = ("Two graphs. (a) The density of the air in kilograms per cubic metre, from 0 to 1.2, against the height z in "
       "kilometres, from 0 to 86. The curve falls fast from 1.225 at the ground and is close to zero above 40 "
       "kilometres. Shaded trapezoids of the width 10 kilometres stand under it, their straight tops above the "
       "curve, the most so in the first two strips. (b) The fraction of the air below the height z, from 0 to 1, "
       "against z from 0 to 40 kilometres. It rises fast and levels off near 1. Dashed lines mark one half at 5.5 "
       "kilometres, 0.74 at 10 kilometres and 0.99 at 30 kilometres.")


@figure("f3-03-air-column", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def column(a, b):
    f = ph.Frame(a, (0, 90), (0, 1.3), box=(0, 0, 2.4, 1.6))
    f.axes("z", "\\rho", "km", "kg/m^3", xticks=[0, 20, 40, 60, 80], yticks=[0, 0.4, 0.8, 1.2], grid=False)
    zc, rc = Z[COARSE], RHO[COARSE]
    for k in range(len(zc) - 1):
        a.region([f(zc[k], 0), f(zc[k + 1], 0), f(zc[k + 1], rc[k + 1]), f(zc[k], rc[k])], color="ink", k=0.88,
                 edge="muted", width=style.CONSTR)
    f.curve((Z, RHO))
    a.caption = "the density"

    g = ph.Frame(b, (0, 40), (0, 1.05), box=(0, 0, 2.4, 1.6))
    g.axes("z", "", "km", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1.0], grid=False)
    g.curve((Z[:41], CUM[:41]))
    for z, q, lab in ((HALF, 0.5, "5.5"), (10.0, float(CUM[10]), "0.74"), (30.0, float(CUM[30]), "0.99")):
        b.segment(g(z, 0), g(z, q), color="ink", width=style.CTRL, dash="dashed")
        b.segment(g(0, q), g(z, q), color="ink", width=style.CTRL, dash="dashed")
        g.point(z, q)
    b.label(g(HALF, 0.5), "5.5\\ \\mathrm{km}", pos="below right")
    b.label(g(10.0, float(CUM[10])), "0.74", pos="below right")
    b.label(g(30.0, float(CUM[30])), "0.99", pos="below")
    b.caption = "the fraction below z"
