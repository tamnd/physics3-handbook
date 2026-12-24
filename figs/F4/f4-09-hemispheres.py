"""F4, Chapter 9, fig:lgd-hemispheres. Two hemispheres at +V0 and -V0, from the first five terms of eq:lgd-sphere.

The still of the moving figure lgd-series at its start: the weights c0 to c4 = 0, 1.5, 0, -0.875, 0 (in V0), those of
eq:lgd-step. (a) The sum on the sphere against theta from 0 to 180 degrees (accent) and the pattern +1 above the
equator and -1 below (dashed); the sum peaks at 1.23 near theta = 49 degrees and is 0.625 at the pole (asserted).
(b) The potential on the axis against z/a from -3 to 3: inside, the sum of c_l (z/a)^l; outside, the sum of c_l
(a/|z|)^(l + 1) times the sign (-1)^l below the ball (accent); and the full series in closed form (dashed), a/z -
(a^2 - z^2)/(z (a^2 + z^2)^(1/2)) inside and 1 - (z^2 - a^2)/(z (z^2 + a^2)^(1/2)) outside, odd in z. The sphere is at
z = +-a (thin lines). The closed form is asserted against the sum of the series of eq:lgd-step to l = 199 at z = 0.5 a
and 2 a.
"""

import math

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = (0.0, 1.5, 0.0, -0.875, 0.0)
TH = np.linspace(0, 180, 361)
SURF = sum(c * legendre(l, np.cos(np.radians(TH))) for l, c in enumerate(C))
assert round(float(SURF.max()), 2) == 1.23 and abs(TH[SURF.argmax()] - 49) < 0.6 and SURF[0] == 0.625


def axis_sum(z, cs):
    if abs(z) <= 1:
        return sum(c * z ** l for l, c in enumerate(cs))
    s = 1 if z > 0 else -1
    return sum(c * s ** l * abs(z) ** -(l + 1) for l, c in enumerate(cs))


def axis_full(z):
    if z == 0:
        return 0.0
    s, u = math.copysign(1, z), abs(z)
    if u <= 1:
        return s * (1 / u - (1 - u * u) / (u * math.sqrt(1 + u * u)))
    return s * (1 - (u * u - 1) / (u * math.sqrt(u * u + 1)))


XG, WG = np.polynomial.legendre.leggauss(120)
CS = [(2 * l + 1) * float(np.sum(WG / 2 * legendre(l, (XG + 1) / 2))) if l % 2 else 0.0 for l in range(200)]
for z in (0.5, 2.0):
    assert abs(axis_sum(z, CS) - axis_full(z)) < 2e-3
ZS = np.linspace(-3, 3, 601)
AX5 = np.array([axis_sum(z, C) for z in ZS])
AXF = np.array([axis_full(z) for z in ZS])

ALT = ("(a) Against theta from 0 to 180 degrees, the dashed pattern of the two halves, 1 above the equator and -1 "
       "below, and the highlighted sum of five terms: it rises from 0.625 at the north pole to 1.23 near 49 "
       "degrees, crosses zero at the equator and mirrors this below. (b) The potential on the axis against z over a "
       "from -3 to 3, with thin lines at the sphere, z = a and z = -a. The highlighted five-term sum and the dashed "
       "full series both pass through zero at the centre with the same slope and nearly agree inside, but at the "
       "sphere the sum reaches only 0.625 while the full series reaches 1; outside both fall back toward zero.")


@figure("f4-09-hemispheres", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def hemispheres(a, b):
    f = ph.Frame(a, (0, 180), (-1.4, 1.4), box=(0, 0, 2.0, 1.6))
    f.axes("\\theta", "V/V_0", "{}^\\circ", "", xticks=[0, 90, 180], yticks=[-1, 0, 1], grid=False, xat=-1.4)
    a.path([f(0, 0), f(180, 0)], color="light", width=style.GRID)
    f.curve(([0, 90, 90, 180], [1, 1, -1, -1]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((TH, SURF), color="accent", width=style.CURVE)
    a.caption = "on the sphere"

    g = ph.Frame(b, (-3, 3), (-1.2, 1.2), box=(0, 0, 2.0, 1.6))
    g.axes("z/a", "", xticks=[-3, -1, 0, 1, 3], yticks=[-1, 0, 1], grid=False, xat=-1.2, yat=-3)
    b.path([g(-3, 0), g(3, 0)], color="light", width=style.GRID)
    for z in (-1, 1):
        b.path([g(z, -1.2), g(z, 1.2)], color="ink", width=style.CONSTR)
    g.curve((ZS, AXF), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((ZS, AX5), color="accent", width=style.CURVE)
    b.caption = "on the axis"
