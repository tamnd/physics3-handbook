"""F3, Chapter 2, fig:ser-exr-dipole-side. The field of a dipole on its perpendicular bisector (@exr:ser-dipole-side).

+q at (-d/2, 0) and -q at (d/2, 0) with d = 1.5, and the point P at r = 2.4 on the line at a right angle through the
middle M. The field of +q at P points away from +q, the field of -q toward -q; they have the same length, drawn 0.9.
Their sum (accent) is parallel to the dipole axis and points from + to - (asserted with physics.field_at, which also
gives |E| = q d (r^2 + d^2/4)^(-3/2) in units with 4 pi eps0 = 1, the formula of part (a); asserted, not drawn).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

D, R, Q = 1.5, 2.4, 1.0
PLUS, MINUS = np.array([-D / 2, 0.0]), np.array([D / 2, 0.0])
M, P = np.array([0.0, 0.0]), np.array([0.0, R])
EP = ph.field_at([(Q, PLUS)], P)
EM = ph.field_at([(-Q, MINUS)], P)
ES = EP + EM
assert abs(np.hypot(*EP) - np.hypot(*EM)) < 1e-12 and abs(ES[1]) < 1e-12 and ES[0] > 0
assert abs(ES[0] - Q * D * (R ** 2 + D ** 2 / 4) ** -1.5) < 1e-12
LEN = 0.9                                       # the drawn length of each field
S = LEN / np.hypot(*EP)

ALT = ("A charge plus q on the left and a charge minus q on the right, a distance d apart on a horizontal line, with "
       "their middle marked. A dashed line goes straight up from the middle to a point P at the distance r. At P "
       "two arrows: one points away from plus q, up and to the right, and one points toward minus q, down and to the "
       "right. Their sum, in the accent colour, points straight to the right, parallel to the line of the charges, "
       "from plus to minus.")


@figure("f3-02-exr-dipole-side", size=(3.4, 2.8), alt=ALT)
def dipole(c):
    c.segment(PLUS, MINUS, color="muted", width=style.CONSTR)
    c.helper(M, P)
    c.helper(PLUS, P)
    c.helper(MINUS, P)
    c.right_angle(M, MINUS, P, s=5)
    c.point(M, "M", pos="below", r=1.6)
    ph.charge(c, PLUS, 1.0)
    ph.charge(c, MINUS, -1.0)
    c.label(PLUS, "+q", pos="left", gap=8)
    c.label(MINUS, "-q", pos="right", gap=8)
    ph.dimension(c, PLUS, MINUS, "d", offset=-0.42)
    ph.dimension(c, M, P, "r", offset=0.3)
    c.arrow(P, P + S * EP, color="ink", width=style.VECTOR, label="\\mathbf{E}_+", pos="above")
    c.arrow(P, P + S * EM, color="ink", width=style.VECTOR, label="\\mathbf{E}_-", pos="below")
    c.arrow(P, P + S * ES, color="accent", width=style.CURVE, label="\\mathbf{E}", pos="right")
    c.point(P, "P", pos="above left", r=1.8)
