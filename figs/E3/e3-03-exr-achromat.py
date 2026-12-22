"""E3, Chapter 3, fig:lns-exr-achromat (exr:lns-achromat-design). A cemented achromat drawn to the shape of the
exercise, in units of the radius R of the crown lens. The crown lens is equiconvex: its front face has the radius R,
its back face -R. The flint lens fits that face (radius -R), and its last face has the radius R_2. For f = 200 mm,
N-BK7 (n_d = 1.5168, V_d = 64.17) and N-F2 (n_d = 1.62005, V_d = 36.43), eq:lns-achromat gives R_2 about 19 R with the
centre on the left, so the last face is nearly flat; the shapes use that ratio, and no number is printed because the
exercise asks for them. The half-aperture is 0.8 R and the thin edge of the crown lens is 0.06 R.
"""

import numpy as np

from _e3_03 import W, axis
from phb.figlib import figure, style

N1, V1, N2, V2, P = 1.5168, 64.17, 1.62005, 36.43, 1.0 / 200.0
P1 = P * V1 / (V1 - V2)
P2 = -P * V2 / (V1 - V2)
R_MM = 2 * (N1 - 1) / P1
R2_MM = 1.0 / (-1.0 / R_MM - P2 / (N2 - 1))
assert round(P1 + P2, 12) == round(P, 12) and abs(P1 / V1 + P2 / V2) < 1e-15
assert R2_MM < 0 and abs(R2_MM) > 10 * R_MM
K2 = R2_MM / R_MM                      # the last radius in units of R

A, EDGE, T_FLINT = 0.8, 0.06, 0.08
SAG = 1.0 - np.sqrt(1.0 - A * A)
T_CROWN = 2 * SAG + EDGE
YS = np.linspace(-A, A, 61)


def front(y):
    return 1.0 - np.sqrt(1.0 - y * y)            # radius R, centre at x = R


def cemented(y):
    return T_CROWN - 1.0 + np.sqrt(1.0 - y * y)  # radius -R, centre at x = T_CROWN - R


def last(y):
    v = T_CROWN + T_FLINT
    return v + K2 + np.sqrt(K2 * K2 - y * y)     # radius K2 < 0, centre at x = v + K2


assert abs(cemented(0.0) - T_CROWN) < 1e-12 and abs(last(0.0) - T_CROWN - T_FLINT) < 1e-12
assert last(A) > last(0.0) - 0.03

ALT = ("A cemented lens of two parts on one axis. On the left is a lens of crown glass that bulges equally on both "
       "faces, with the radius R in front and minus R behind. On the right a lens of flint glass fits the back face "
       "of the crown lens. It is thin in the middle and thick at the edge, and its last face, of radius R2, is "
       "nearly flat.")


@figure("e3-03-exr-achromat", size=(W(0.6), 1.65), alt=ALT)
def achromat(c):
    c.view(-0.85, 1.75, -1.15, 1.05)
    crown = [(front(y), y) for y in YS] + [(cemented(y), y) for y in YS[::-1]]
    flint = [(cemented(y), y) for y in YS] + [(last(y), y) for y in YS[::-1]]
    c.region(crown, color="muted", k=0.82)
    c.region(flint, color="muted", k=0.55)
    c.polygon(crown, color="ink", width=style.VECTOR)
    c.polygon(flint, color="ink", width=style.VECTOR)
    axis(c, -0.75, 1.65)
    y = 0.5
    c.segment((-0.3, 0.62), (front(y), y), color="muted", width=style.CONSTR)
    c.label((-0.3, 0.62), "R", pos="left")
    c.segment((cemented(A), A), (cemented(A) - 0.1, 0.95), color="muted", width=style.CONSTR)
    c.label((cemented(A) - 0.1, 0.95), "-R", pos="above")
    c.segment((last(y), y), (1.2, 0.62), color="muted", width=style.CONSTR)
    c.label((1.2, 0.62), "R_2", pos="right")
    c.segment((T_CROWN / 2 - 0.05, -0.55), (-0.2, -0.95), color="muted", width=style.CONSTR)
    c.text((-0.2, -0.95), "crown", pos="left")
    c.segment((cemented(-0.62) + 0.12, -0.62), (1.1, -0.95), color="muted", width=style.CONSTR)
    c.text((1.1, -0.95), "flint", pos="right")
