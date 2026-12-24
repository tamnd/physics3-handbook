"""A1, Chapter 12, fig:bbg-recession. The speed of recession today, in units of the speed of light, against the
redshift, in the Planck model.

The speed of recession today of a galaxy is v = H0 D, with D its proper distance now, the comoving distance
D = (c/H0) integral from a to 1 of da' / (a'^2 E(a')), a = 1/(1 + z) (figs/A1/_a1_12b.py, planck2020). So
v/c = D / (c/H0), with c/H0 = 14.51 Gly. It passes c at z = 1.482, where D = c/H0; Davis and Lineweaver (davis2004)
find z = 1.46 for Omega_m = 0.3, Omega_Lambda = 0.7, and this program gives 1.457 for that model. At z = 10,
v = 2.16 c. The CMB, at z = 1100, recedes at 3.12 c (D = 45.2 Gly), near the limit 3.18 c of z -> infinity.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import D_HUBBLE, comoving

Z1, V1 = 10.0, 3.5
ZZ = np.linspace(0, Z1, 401)
VV = np.array([comoving(1 / (1 + z)) / D_HUBBLE for z in ZZ])


def speed(z: float, model=None) -> float:
    return comoving(1 / (1 + z), *(() if model is None else (model,))) / D_HUBBLE


def crossing(model=None) -> float:
    """The redshift at which v = c, by bisection."""
    lo, hi = 1.0, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if speed(mid, model) < 1 else (lo, mid)
    return (lo + hi) / 2


Z_C = crossing()
V_CMB = speed(1100.0)

assert abs(D_HUBBLE - 14.51) < 0.005 and abs(Z_C - 1.482) < 0.001
assert abs(crossing((0.3, 0.7, 0.0)) - 1.46) < 0.005                    # the model of davis2004
assert abs(VV[-1] - 2.165) < 0.001 and abs(V_CMB - 3.118) < 0.001 and abs(speed(1e5) - 3.18) < 0.005
assert abs(VV[1] / ZZ[1] - 1) < 0.02                                    # v = cz near z = 0

ALT = ("A graph of the speed of recession today, in units of the speed of light, from 0 to 3.5, against the "
       "redshift, from 0 to 10. The curve rises from zero, steeply at first and then more and more slowly, and "
       "reaches 2.2 at a redshift of 10. A dot marks where it crosses the speed of light, at a redshift of 1.48: "
       "every galaxy beyond it recedes faster than light today. A dashed line near the top marks 3.1, the speed of "
       "recession of the gas that sent out the cosmic microwave background, at a redshift of 1100.")


@figure("a1-12-recession", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def recession(c):
    f = ph.Frame(c, (0, Z1), (0, V1), box=(0, 0, 4.0, 2.4))
    f.axes("z", "v/c", "", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3], over=(0.2, 0.15))
    c.path([f(0, 1), f(Z1, 1)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(Z1, 1), "speed of light", pos="below left", gap=3, color="muted")
    c.path([f(0, V_CMB), f(Z1, V_CMB)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(Z1, V_CMB), "CMB, $z = 1100$: 3.1", pos="above left", gap=3, color="muted")
    f.curve((ZZ, VV), color="accent", width=style.CURVE)
    c.path([f(Z_C, 0), f(Z_C, 1)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(Z_C, 1), color="accent", r=2.0)
    c.label(f(Z_C, 1), "z = 1.48", pos="above left", gap=3, color="accent")
    c.text(f(5.5, 1.35), "faster than light", pos="center", color="accent")
    c.text(f(5.5, 0.55), "slower than light", pos="center", color="muted")
