"""F3, Chapter 2, fig:ser-dipole. The field on the axis of a dipole and its far field, on log-log axes.

With u = r/d, the field in units of p/(4 pi eps0 d^3) is 1/(u - 1/2)^2 - 1/(u + 1/2)^2 (@eq:ser-dipole-exact, solid)
and the far field is 2/u^3 (dashed), a straight line of slope -3 (asserted), for u from 0.6 to 30. At u = 5 (accent)
the exact field is 0.016325 and the far field 0.016000, and their ratio is 1/0.99^2 = 1.0203, as in
@ex:ser-dipole-five (asserted). At u = 10 the ratio is 1.005, the half percent of the text (asserted).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

U0, U1 = 0.6, 30.0


def exact(u):
    return 1 / (u - 0.5) ** 2 - 1 / (u + 0.5) ** 2


def far(u):
    return 2 / u ** 3


assert round(exact(5.0), 6) == 0.016325 and round(far(5.0), 6) == 0.016
assert round(exact(5.0) / far(5.0), 4) == 1.0203 and abs(exact(5.0) / far(5.0) - 1 / 0.99 ** 2) < 1e-12
assert round(exact(10.0) / far(10.0), 3) == 1.005
assert abs((math.log10(far(20.0)) - math.log10(far(2.0))) / (math.log10(20.0) - math.log10(2.0)) + 3) < 1e-12

US = np.logspace(math.log10(U0), math.log10(U1), 301)
LX, LE, LF = np.log10(US), np.log10(exact(US)), np.log10(far(US))

ALT = ("A graph on log-log axes of the field on the axis of a dipole, in units of p over 4 pi epsilon 0 d cubed, "
       "against r over d from 0.6 to 30. The far field, dashed, is a straight line that falls by three powers of ten "
       "for each power of ten in r over d. The exact field, solid, lies above it near the dipole, where it rises "
       "steeply toward r = d/2, and joins it farther out. A dot marks r = 5 d, where the two differ by 2 percent and "
       "already look the same.")


@figure("f3-02-dipole", size=(4.5, 2.6), alt=ALT)
def dipole(c):
    f = ph.Frame(c, (LX[0], LX[-1]), (-4.6, 2.3), box=(0, 0, 4.4, 2.6))
    xt = [1, 2, 5, 10, 20]
    f.axes("r/d", "4\\pi\\varepsilon_0 d^3 E/p", xticks=[math.log10(u) for u in xt],
           xticklabels=[str(u) for u in xt], yticks=[-4, -2, 0, 2],
           yticklabels=["10^{-4}", "10^{-2}", "1", "10^{2}"])
    f.curve((LX, LF), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((LX, LE), color="ink", width=style.CURVE)
    k = 6
    c.text(f(LX[k], LE[k]), "exact", pos="right", gap=5)
    u = 2.0
    c.text(f(math.log10(u), math.log10(far(u))), "far field", pos="below left", gap=3)
    f.point(math.log10(5.0), math.log10(exact(5.0)), "r = 5d", pos="above right", color="accent", r=2.2)
