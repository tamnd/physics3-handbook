"""F3, Chapter 9, fig:crv-dipole-parts. The field of a small magnet split into B_r and B_theta (ex:crv-dipole).

The plane through the moment m = 1.0 A m^2 along +z, in centimetres. Field lines r = L sin^2(theta) for L = 4, 7.5 and
13.33 cm on both sides, with arrows; L = 10/sin^2(60 deg) = 13.33 cm (asserted) is the line through the point of the
example, r = 10 cm at theta = 60 degrees, where B_r = 100.0 uT and B_theta = 86.6 uT (asserted from
eq:crv-dipole-field with mu0/(4 pi) = 1e-7 T m/A). The parts B_r r-hat and B_theta theta-hat (ink) and the sum B
(accent) are drawn at 3 cm per 100 uT, and the sum is tangent to the field line (asserted). A bar shows 5 cm.
"""

import math

import numpy as np
from _f3_09 import dipole, dipole_line

from phb.figlib import WIDE, figure, style

R0, T0 = 10.0, 60.0
br, bt = (1e-7 * 1.0 / 0.10 ** 3 * x * 1e6 for x in dipole(1.0, T0))
assert round(br, 1) == 100.0 and round(bt, 1) == 86.6
L0 = R0 / math.sin(math.radians(T0)) ** 2
assert round(L0, 2) == 13.33
t = math.radians(T0)
P = R0 * np.array([math.sin(t), math.cos(t)])
RH, TH = np.array([math.sin(t), math.cos(t)]), np.array([math.cos(t), -math.sin(t)])
SC = 3.0 / 100.0
B = SC * (br * RH + bt * TH)
line = dipole_line(L0, n=4001)
k = int(np.argmin(np.linalg.norm(line - P, axis=1)))
tan = line[k + 1] - line[k - 1]
assert abs(tan[0] * B[1] - tan[1] * B[0]) / (np.linalg.norm(tan) * np.linalg.norm(B)) < 1e-2

ALT = ("Field lines of a small magnet at the centre, whose moment m points up: loops leave the top of the magnet, "
       "swing out to both sides and come back into the bottom. A dashed line from the magnet to a point up and to "
       "the right makes the angle theta with the vertical axis. At the point two arrows show the parts of the "
       "field: B r along the dashed line, away from the magnet, and B theta at right angles to it, pointing down "
       "and out. Their sum B points out and a little down, along the field line through the point. A bar at the "
       "bottom marks 5 cm.")


@figure("f3-09-dipole-parts", size=(WIDE, 2.3), alt=ALT)
def dipole_parts(c):
    c.view(-14.5, 14.5, -6.6, 7.0)
    c.segment((0, -6.4), (0, 6.6), color="muted", width=style.CONSTR, dash="dashed")
    c.label((0, 6.6), "z", pos="right", gap=2)
    for L in (4.0, 7.5, L0):
        xy = dipole_line(L, r_min=0.6)
        for sgn in (1, -1):
            q = xy * np.array([sgn, 1.0])
            c.path(q, color="muted", width=style.CTRL)
            mid = len(q) // 2
            c.path([q[mid - 2], q[mid + 2]], color="muted", width=style.CTRL, arrow="->")
    c.arrow((0, -0.55), (0, 0.55), color="ink", width=style.CURVE)
    c.label((0, 0.1), "\\mathbf{m}", pos="left", gap=3)
    c.segment((0, 0), P, color="muted", width=style.CONSTR, dash="dashed")
    c.arc((0, 0), 2.2, 90 - T0, 90, color="ink", width=style.CTRL)
    c.label(2.9 * np.array([math.sin(t / 2), math.cos(t / 2)]), "\\theta", pos="center")
    c.segment(P + SC * br * RH, P + B, color="muted", width=style.CONSTR, dash="dotted")
    c.segment(P + SC * bt * TH, P + B, color="muted", width=style.CONSTR, dash="dotted")
    c.arrow(P, P + SC * br * RH, color="ink", width=style.VECTOR)
    c.arrow(P, P + SC * bt * TH, color="ink", width=style.VECTOR)
    c.arrow(P, P + B, color="accent", width=style.CURVE)
    c.point(P, r=1.5)
    c.label(P + SC * br * RH, "B_r\\,\\hat{\\mathbf{r}}", pos="above", gap=2)
    c.label(P + SC * bt * TH, "B_\\theta\\,\\hat{\\boldsymbol{\\theta}}", pos="below", gap=2)
    c.label(P + B, "\\mathbf{B}", pos="right", color="accent", gap=2)
    c.segment((8.0, -6.0), (13.0, -6.0), color="ink", width=style.VECTOR)
    c.text((10.5, -6.0), "5 cm", pos="above", gap=2)
