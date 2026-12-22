"""E3, Chapter 2, fig:rfr-exr-lever (exr:rfr-lever). An optical lever seen from above. A lamp sends a beam to a small
mirror on a turning wire; the beam reflects on to a scale 1.00 m away. When the mirror turns by alpha, the reflected
beam turns by 2 alpha (asserted). The angle alpha is drawn at 8 degrees, much larger than in the exercise.
"""

import math

import numpy as np

from _e3_02 import W, mark, ray, unit
from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 4.0
ALPHA = 8.0
M = np.array([0.0, 0.0])
LAMP = np.array([-L, -1.0])


def reflect(d, n):
    return d - 2 * np.dot(d, n) * n


def on_scale(d):
    return M + (-L / d[0]) * d


D = (M - LAMP) / np.linalg.norm(M - LAMP)
N0, N1 = unit(180.0), unit(180.0 + ALPHA)
R0, R1 = reflect(D, N0), reflect(D, N1)
S0, S1 = on_scale(R0), on_scale(R1)
TURN = math.degrees(math.acos(float(np.dot(R0, R1))))
assert abs(TURN - 2 * ALPHA) < 1e-6

ALT = ("An optical lever seen from above. A lamp at the lower left sends a beam to a small mirror on a wire at the "
       "right. The beam reflects back to a scale on the left, 1.00 metre from the mirror. The mirror is drawn in its "
       "first position, dashed, and turned by the angle alpha. The reflected beam turns by two alpha, and its spot "
       "moves up the scale.")


@figure("e3-02-exr-lever", size=(W(0.7), 1.9), alt=ALT)
def exr_lever(c):
    c.view(-4.9, 0.9, -1.75, 2.0)
    c.segment((-L, -0.4), (-L, 1.9), color="ink", width=style.CURVE)
    for i in range(12):
        y = -0.3 + 0.2 * i
        c.segment((-L, y), (-L + 0.1, y), color="ink", width=style.CONSTR)
    c.text((-L, 1.9), "scale", pos="left")
    c.circle(LAMP, 0.12, color="ink", fill="white")
    c.text(LAMP - np.array([0.14, 0.0]), "lamp", pos="left")
    for n, dash in ((N0, "dashed"), (N1, "solid")):
        t = np.array([-n[1], n[0]])
        c.segment(M - 0.55 * t, M + 0.55 * t, color="ink" if dash == "solid" else "muted",
                  width=2.0 if dash == "solid" else style.CTRL, dash=dash)
    c.circle(M, 0.05, color="ink", fill="ink")
    ray(c, LAMP, M, width=style.VECTOR)
    ray(c, M, S0, width=style.CTRL, color="muted", dash="dashed")
    ray(c, M, S1, width=style.VECTOR)
    t0, t1 = np.array([-N0[1], N0[0]]), np.array([-N1[1], N1[0]])
    u0, u1 = -t0, -t1
    c.segment(M + 0.55 * u0, M + 1.2 * u0, color="muted", width=style.CONSTR, dash="dashed")
    c.segment(M + 0.55 * u1, M + 1.2 * u1, color="muted", width=style.CONSTR)
    mark(c, M, M + u0, M + u1, None, r=36)
    bis = (u0 + u1) / np.linalg.norm(u0 + u1)
    c.label(M + 1.03 * bis + np.array([0.06, 0.0]), r"\alpha", pos="right")
    mark(c, M, M + R0, M + R1, r"2\alpha", r=60)
    c.text(M, "mirror", pos="right")
    ph.dimension(c, (-L, -1.45), (0.0, -1.45), r"1.00\ \mathrm{m}")
