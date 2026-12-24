"""F4, Chapter 9, fig:lgd-three-charges. The linear quadrupole of ex:lgd-three-charges on the circle r = 5 cm.

q = 1 nC at z = d and -d, -2q at the origin, d = 1 cm, k = 8.9875517874e9 N m^2/C^2. Against theta from 0 to 180
degrees: (a) the exact sum of the three point potentials (accent), the quadrupole term 2 k q d^2/r^3 P2 (dashed) and
the sum with the term 2 k q d^4/r^5 P4 (thin, on the exact curve). (b) The errors of the two sums, in percent of the
exact value on the axis; the quadrupole error peaks at +1.6 % (near 48.5 and 131.5 degrees) and the other stays
within 0.2 %. Asserted: on the axis 14.979 exact, 14.380 and 14.955; on the equator -6.981, -7.190 and -6.974 V.
"""

import numpy as np
from _f4_09 import legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K, Q, D, R = 8.9875517874e9, 1e-9, 0.01, 0.05
TH = np.linspace(0, 180, 361)
X = np.cos(np.radians(TH))
Z, S = R * X, R * np.sqrt(1 - X ** 2)
EXACT = K * Q * (1 / np.hypot(S, Z - D) - 2 / R + 1 / np.hypot(S, Z + D))
V2 = 2 * K * Q * D ** 2 / R ** 3 * legendre(2, X)
V4 = V2 + 2 * K * Q * D ** 4 / R ** 5 * legendre(4, X)
EQ = 180
assert [round(float(v[0]), 3) for v in (EXACT, V2, V4)] == [14.979, 14.380, 14.955]
assert [round(float(v[EQ]), 3) for v in (EXACT, V2, V4)] == [-6.981, -7.190, -6.974]
TOP = float(EXACT[0])
E2, E4 = 100 * (V2 - EXACT) / TOP, 100 * (V4 - EXACT) / TOP
assert round(float(E2.max()), 1) == 1.6 and np.max(np.abs(E4)) < 0.2

ALT = ("(a) The potential on a circle of radius 5 centimetres round the three charges, against theta from 0 to 180 "
       "degrees: the highlighted exact curve is 15.0 volts at both poles and dips to -7.0 volts at the equator; the "
       "dashed quadrupole term has the same shape a little lower at the poles and a little deeper at the equator; "
       "the thin sum up to l = 4 lies on the exact curve. (b) The errors of the two sums in percent: the quadrupole "
       "is 4 percent low at the poles, 1.6 percent high near 50 and 130 degrees and 1.4 percent low at the "
       "equator; the sum up to l = 4 stays within 0.2 percent.")


@figure("f4-09-three-charges", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def three(a, b):
    f = ph.Frame(a, (0, 180), (-8, 16), box=(0, 0, 2.0, 1.6))
    f.axes("\\theta", "V", "{}^\\circ", "\\mathrm{V}", xticks=[0, 90, 180], yticks=[-5, 0, 5, 10, 15], grid=False,
           xat=0)
    f.curve((TH, EXACT), color="accent", width=style.CURVE)
    f.curve((TH, V2), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((TH, V4), color="ink", width=style.CONSTR)
    a.caption = "the potential"

    g = ph.Frame(b, (0, 180), (-4.5, 2), box=(0, 0, 2.0, 1.6))
    g.axes("\\theta", "", "{}^\\circ", "", xticks=[0, 90, 180], yticks=[-4, -2, 0, 2], grid=False, xat=0)
    g.curve((TH, E2), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((TH, E4), color="ink", width=style.VECTOR)
    b.label(g(90, float(E2[EQ])), "\\ell \\le 2", pos="below", size="small", gap=3)
    b.label(g(90, float(E4[EQ])), "\\ell \\le 4", pos="above", size="small", gap=3)
    b.caption = "the errors in \\%"
