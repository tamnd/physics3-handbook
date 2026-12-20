"""M2, Chapter 1, fig:sho-complex-derivs. The complex amplitudes of x, xdot and xddot (der:sho-complex-derivative).

Drawn for omega0 = 1.5 (units of the time) and x~ = e^{-i phi} with phi = 20 degrees: i omega0 x~ has the size 1.5
and is a quarter turn ahead, and -omega0^2 x~ has the size 2.25 and is half a turn ahead. The dots on the real axis
are the shadows x(0), xdot(0) and xddot(0).
"""

import cmath
import math

from _m2_01 import ACC, V, X

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 1.5
XT = cmath.exp(-1j * math.radians(20))
ARROWS = [(XT, X, "\\tilde{x}", "x"), (1j * W0 * XT, V, "i\\omega_0\\tilde{x}", "\\dot{x}"),
          (-W0 * W0 * XT, ACC, "-\\omega_0^2\\tilde{x}", "\\ddot{x}")]
assert abs(abs(ARROWS[1][0]) - 1.5) < 1e-12 and abs(abs(ARROWS[2][0]) - 2.25) < 1e-12

ALT = ("The complex plane with three arrows from the origin. The arrow x tilde, of length 1, points a little below "
       "the real axis to the right. The arrow i omega zero x tilde, one and a half times as long, points up and a "
       "little to the right, a quarter turn ahead. The arrow minus omega zero squared x tilde, 2.25 times as long, "
       "points to the left and a little up, half a turn ahead. Dashed lines drop from the three tips to dots on the "
       "real axis, labelled x, x dot and x double dot.")


@figure("m2-01-complex-derivs", size=(FULL, 2.6), alt=ALT)
def derivs(c):
    c.path([(-2.6, 0), (1.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -0.6), (0, 1.75)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.6, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 1.75), "\\operatorname{Im}", pos="right")
    for k, (z, col, lab, shadow) in enumerate(ARROWS):
        p = (z.real, z.imag)
        c.arrow((0, 0), p, color=col, width=style.CURVE)
        c.label(p, lab, pos={0: "right", 1: "above right", 2: "above left"}[k], color=col)
        c.segment(p, (p[0], 0), color="muted", width=style.CONSTR, dash="dashed")
        c.point((p[0], 0), shadow, pos="below" if k != 0 else "below right", color=col, r=2.0)
    c.right_angle((0, 0), (XT.real, XT.imag), (ARROWS[1][0].real, ARROWS[1][0].imag))
