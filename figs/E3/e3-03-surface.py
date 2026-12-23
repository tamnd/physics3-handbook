"""E3, Chapter 3, fig:lns-surface. Refraction at one spherical surface, from air (n_1 = 1) into glass (n_2 = 1.52),
with the vertex V at the origin and the centre C at x = R = 1 to the right.

The ray from O rises at alpha = 20 degrees and meets the surface at P, where the normal through C makes
varphi = 55 degrees with the axis; P is at the height h = R sin(varphi) = 0.819. So theta_1 = alpha + varphi = 75
degrees, Snell's law (refract) gives theta_2 = 39.5 degrees, and the ray goes on down at beta = varphi - theta_2 = 15.5
degrees and crosses the axis at I, x = 3.38, to the right of C. The angles are much larger than paraxial ones.
"""

import math

import numpy as np

from _e3_03 import N_GLASS, W, axis, glass, mark, ray, refract, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

R, PHI, ALPHA = 1.0, 55.0, 20.0
C = np.array([R, 0.0])
V = np.array([0.0, 0.0])
P = C + R * unit(180.0 - PHI)
H = P[1]
O = np.array([P[0] - H / math.tan(math.radians(ALPHA)), 0.0])
D_OUT = refract(unit(ALPHA), (P - C) / R, 1.0, N_GLASS)
BETA = -math.degrees(math.atan2(D_OUT[1], D_OUT[0]))
I = P + (H / -D_OUT[1]) * D_OUT
TH1 = ALPHA + PHI
TH2 = PHI - BETA
assert abs(math.sin(math.radians(TH1)) - N_GLASS * math.sin(math.radians(TH2))) < 1e-12
assert round(TH1) == 75 and round(TH2, 1) == 39.5 and round(BETA, 1) == 15.5
assert abs(I[1]) < 1e-12 and I[0] > C[0] and 0 < BETA < PHI

XR = I[0] + 0.55

ALT = ("A curved glass surface, with air on the left and glass on the right, and its centre C to the right of the "
       "vertex V. A ray from the point O on the axis rises at the angle alpha and meets the surface at the point P, "
       "at the height h. A dashed normal goes from P through C at the angle phi to the axis. The ray meets the "
       "surface at theta 1 from the normal. In the glass it goes on at theta 2 from the normal, down at the angle "
       "beta, and crosses the axis at I, to the right of C.")


@figure("e3-03-surface", size=(W(0.85), 2.0), alt=ALT)
def surface(c):
    c.view(O[0] - 0.35, XR, -0.4, 1.15)
    a = np.radians(np.linspace(108, 252, 73))
    arc = [(C[0] + R * math.cos(t), R * math.sin(t)) for t in a]
    glass(c, arc + [(XR, arc[-1][1]), (XR, arc[0][1])])
    c.path(arc, color="ink", width=style.VECTOR)
    axis(c, O[0] - 0.3, XR)
    c.segment(P + 0.45 * (P - C), C + 0.25 * (C - P), color="muted", width=style.CTRL, dash="dashed")
    ray(c, O, P)
    ray(c, P, I + 0.3 * D_OUT, at=0.5)
    ph.dimension(c, (P[0], 0.0), P, "h")
    mark(c, O, O + (1, 0), P, r"\alpha", r=34)
    mark(c, C, V, P, r"\varphi", r=16)
    mark(c, P, P + (P - C), O, r"\theta_1", r=20)
    mark(c, P, C, I, r"\theta_2", r=24)
    mark(c, I, C, P, r"\beta", r=34)
    c.point(O, "O", pos="below")
    c.point(V, "V", pos="below left")
    c.point(C, "C", pos="below left")
    c.point(I, "I", pos="below")
    c.label(P, "P", pos=80)
    c.label((O[0] + 0.2, 0.85), "n_1 = 1", pos="center")
    c.label((XR - 0.55, 0.85), r"n_2 = 1.52", pos="center")
