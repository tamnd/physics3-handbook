"""E3, Chapter 3, fig:lns-lensmaker. A lens as two spherical surfaces, drawn thick, n = 1.52, in the units of the
drawing. The first face has its vertex at x = 0 and R_1 = +1 (centre C_1 at x = 1, to the right); the second face has
its vertex at x = T = 0.55 and R_2 = -2 (centre C_2 at x = -1.45, to the left).

The object O is at s_o = 4 in front of the first face. That face alone would bring the rays to I_1, at
surface_image(4, 1, 1.52, 1) = 5.63 behind it, in glass that went on for ever. For the second face I_1 is a virtual
object, s_o = -(5.63 - T); the face brings the rays to I, 1.79 behind it (x = 2.34), nearer than I_1. The rays are
paraxial: each one bends at the drawn face towards the paraxial image of that face.
"""

import math

import numpy as np

from _e3_03 import N_GLASS, W, axis, glass, hit_sphere, ray, surface_image
from phb.figlib import figure, style

R1, R2, T, A = 1.0, -2.0, 0.55, 0.75
C1 = np.array([R1, 0.0])
C2 = np.array([T + R2, 0.0])
SO = 4.0
O = np.array([-SO, 0.0])
X_I1 = surface_image(SO, 1.0, N_GLASS, R1)
X_I = T + surface_image(-(X_I1 - T), N_GLASS, 1.0, R2)
I1 = np.array([X_I1, 0.0])
I = np.array([X_I, 0.0])
assert round(X_I1, 2) == 5.63 and round(X_I - T, 2) == 1.79 and 0 < X_I < X_I1
assert R1 > 0 > R2 and C1[0] > 0 and C2[0] < 0

ALT = ("A lens drawn thick, with two curved faces and glass between them. The centre C 1 of the first face lies to "
       "the right of the lens, and the centre C 2 of the second face lies to the left. Rays from the point O on the "
       "axis bend at the first face towards the point I 1, far behind the lens. Dashed lines continue them to I 1. "
       "The second face bends them more, and they meet at the image I, nearer than I 1.")


def face1(y):
    return np.array([C1[0] - math.sqrt(R1 * R1 - y * y), y])


@figure("e3-03-lensmaker", size=(W(0.85), 1.7), alt=ALT)
def lensmaker(c):
    c.view(-4.45, 6.0, -1.0, 1.0)
    g1, g2 = math.degrees(math.asin(A / R1)), math.degrees(math.asin(A / -R2))
    f1 = [C1 + R1 * np.array([math.cos(t), math.sin(t)]) for t in np.radians(np.linspace(180 - g1, 180 + g1, 41))]
    f2 = [C2 - R2 * np.array([math.cos(t), math.sin(t)]) for t in np.radians(np.linspace(-g2, g2, 41))]
    glass(c, f1 + f2)
    c.polygon(f1 + f2, color="ink", width=style.VECTOR)
    axis(c, -4.3, 5.9)
    for y in (0.62, 0.32):
        p1 = face1(y)
        d = (I1 - p1) / np.linalg.norm(I1 - p1)
        p2 = hit_sphere(p1, d, C2, -R2, far=True)
        ray(c, O, p1, width=style.VECTOR, at=0.6)
        ray(c, p1, p2, width=style.VECTOR, arrow=False)
        c.segment(p2, I1, color="accent", width=style.CTRL, dash="dashed")
        e = I + 0.25 * (I - p2)
        ray(c, p2, e, width=style.VECTOR, at=0.5)
    c.point(O, "O", pos="below")
    c.point(I1, "I_1", pos="below")
    c.point(I, "I", pos="below")
    c.point(C1, "C_1", pos="below right")
    c.point(C2, "C_2", pos="below left")
    q1 = C1 + R1 * np.array([math.cos(math.radians(205)), math.sin(math.radians(205))])
    q2 = C2 - R2 * np.array([math.cos(math.radians(-20)), math.sin(math.radians(-20))])
    c.arrow(C1, q1, color="muted", width=style.CONSTR, label="R_1", at=0.5, pos="below right")
    c.arrow(C2, q2, color="muted", width=style.CONSTR, label="R_2", at=0.45, pos="below")
