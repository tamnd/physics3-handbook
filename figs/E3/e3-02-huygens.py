"""E3, Chapter 2, fig:rfr-huygens. Huygens' construction at a boundary from air into water (n = 1.333), for a wave
at 50 degrees. While B goes the distance BD = AD sin(theta_1) to the boundary, the wavelet from A grows to the
radius AE = BD/n. The new wavefront DE touches it at E, so sin(theta_2) = AE/AD, which is Snell's law (asserted).
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, mark, ray, snell, unit, water
from phb.figlib import figure, style

T1 = 50.0
T2 = snell(T1)
AD = 3.0
A = np.array([0.0, 0.0])
D = np.array([AD, 0.0])
U1 = unit(-90 + T1)
U2 = unit(-90 + T2)
BD = AD * math.sin(math.radians(T1))
B = D - BD * U1
AE = BD / N_WATER
E = A + AE * U2
assert abs(np.dot(E - D, U2)) < 1e-9 and abs(AE / AD - math.sin(math.radians(T2))) < 1e-12

ALT = ("A horizontal boundary with air above and water, shaded, below. A plane wavefront AB comes down from the upper "
       "left at an angle to the boundary; its end A already touches the boundary at the left, and its other end B is "
       "still above it. Parallel rays, at right angles to the wavefront, go through A and B. B reaches the boundary at "
       "D. In the same time a circular wavelet from A grows into the water to a smaller radius, to the point E. The "
       "new wavefront DE touches the wavelet, and the refracted rays go on through E and D, bent towards the normal.")


@figure("e3-02-huygens", size=(W(0.85), 2.5), alt=ALT)
def huygens(c):
    c.view(-1.6, 4.6, -2.4, 2.6)
    water(c, -1.5, 4.5, -2.3, 0.0)
    c.segment((-1.5, 0.0), (4.5, 0.0), color="ink", width=style.VECTOR)
    c.segment(A, B, color="ink", width=style.CURVE)
    c.segment(D, E, color="ink", width=style.CURVE)
    th = np.linspace(180, 360, 90)
    c.path(np.stack([AE * np.cos(np.radians(th)), AE * np.sin(np.radians(th))], 1), color="muted",
           width=style.CTRL, dash="dashed")
    for p in (A, B):
        ray(c, p - 1.4 * U1, p if p is A else D, width=style.VECTOR)
    ray(c, A, A + 2.0 * U2, width=style.VECTOR, at=0.8)
    ray(c, D, D + 1.4 * U2, width=style.VECTOR, at=0.8)
    c.segment(A, E, color="muted", width=style.CONSTR)
    c.right_angle(E, A, D)
    mark(c, A, D, B, r"\theta_1", r=16)
    mark(c, D, A, E, r"\theta_2", r=18)
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="above")
    c.point(D, "D", pos="above right")
    c.point(E, "E", pos="below")
    c.text((4.4, 0.0), "air", pos="above left")
    c.text((4.4, 0.0), "water", pos="below left")
