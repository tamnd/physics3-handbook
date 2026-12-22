"""F4, Chapter 1, fig:anf-charge-pair. The field of two opposite line charges from one complex potential.

The charges +lambda at z = -a and -lambda at z = +a, a = 5.0 cm, of ex:anf-line-pair, drawn in cm as discs of radius
0.6 cm. The equipotentials |z - a|/|z + a| = m for m = 1/8, 1/4, 1/2, 1 (the imaginary axis), 2, 4 and 8 are circles
(dashed; apollonius() of _f4_01), equal steps (lambda/(2 pi eps0)) ln 2 of the potential apart. The field lines are
the arcs of the circles through both charges that leave +lambda at the angles k pi/8 (arc_through() of _f4_01), and
the axis. The point P = (3, 4) cm lies on the equipotential m = 1/2 and on the field line |z| = a; the field there,
from -conj(Phi'), is E = (719.0, -539.3) V/m (accent arrow, at 1 cm for 300 V/m; asserted with the sum of the two
fields of the charges).
"""

import math

import numpy as np
from _f4_01 import A, K, P, apollonius, arc_through, dphi

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

CM = 100.0
E = -np.conj(dphi(P))
assert abs(E - complex(719.0, -539.3)) < 0.05
s1, s2 = P + A, P - A
assert abs(E - (K * s1 / abs(s1) ** 2 - K * s2 / abs(s2) ** 2)) < 1e-9
assert abs(abs(P - A) / abs(P + A) - 0.5) < 1e-12 and abs(abs(P) - A) < 1e-12
MS = [1 / 8, 1 / 4, 1 / 2, 2, 4, 8]
BOX = (-13.0, 13.0, -7.0, 7.0)
RQ = 0.6

ALT = ("Two line charges seen end on, 10 cm apart: a disc with a plus sign on the left and a disc with a minus "
       "sign on the right. "
       "Field lines leave the positive charge in all directions and arc over and under to the negative charge, "
       "each line an arc of a circle through both charges; the straight line between them is one of them. Dashed "
       "circles round each charge, smaller near the charges, are the equipotentials, and the vertical line midway "
       "is the equipotential of zero. A point P up and to the left of the negative charge carries a coloured arrow, "
       "the field, pointing down to the right, along the field line through P.")


@figure("f4-01-charge-pair", size=(FULL, 2.9), alt=ALT)
def charge_pair(c):
    c.view(*BOX)
    for m in MS:
        xc, r = apollonius(m)
        c.circle((xc * CM, 0.0), r * CM, color="muted", width=style.CTRL, dash="dashed")
    c.segment((0.0, BOX[2]), (0.0, BOX[3]), color="muted", width=style.CTRL, dash="dashed")
    c.segment((-A * CM + RQ, 0.0), (A * CM - RQ, 0.0), color="ink", width=style.VECTOR)
    c.segment((BOX[0], 0.0), (-A * CM - RQ, 0.0), color="ink", width=style.VECTOR)
    c.segment((A * CM + RQ, 0.0), (BOX[1], 0.0), color="ink", width=style.VECTOR)
    for k in range(1, 8):
        pts = arc_through(k * math.pi / 8) * CM
        far = np.hypot(pts[:, 0] + A * CM, pts[:, 1]) > RQ
        far &= np.hypot(pts[:, 0] - A * CM, pts[:, 1]) > RQ
        pts = pts[far]
        for sgn in (1, -1):
            q = pts * np.array([1, sgn])
            c.path(q, color="ink", width=style.VECTOR)
            inside = [i for i in range(len(q) - 1) if BOX[0] < q[i, 0] < BOX[1] and BOX[2] < q[i, 1] < BOX[3]]
            i = inside[len(inside) // 2]
            c.arrow(q[i], q[i + 4], color="ink", width=style.VECTOR)
    ph.charge(c, (-A * CM, 0.0), 1, r=RQ)
    ph.charge(c, (A * CM, 0.0), -1, r=RQ)
    p = np.array([P.real, P.imag]) * CM
    e = np.array([E.real, E.imag]) / 300.0
    c.arrow(p, p + e, color="accent", width=style.CURVE, label="\\mathbf{E}", pos="above right")
    c.point(p, "P", pos="above left", r=2.2, color="accent", lcolor="accent")
