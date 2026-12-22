"""E3, Chapter 1, fig:lit-foucault. Foucault's turning mirror.

Light from the slit S falls on a plane mirror R, which turns fast, and goes to a concave mirror M whose centre of
curvature is at R, so that M sends the light straight back to R. In the time 2L/c of the trip the mirror R turns by the
angle theta = omega 2L/c, and the returning light leaves R turned by 2 theta: it comes back to S', beside S. The angle is
drawn as 6 degrees; in the experiment it is about a milliradian (sec:lit-speed).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

S = np.array([-3.2, 1.1])
THETA = math.radians(6.0)
u_in = S / np.linalg.norm(S)                   # from R toward S
n0 = (u_in + np.array([1.0, 0.0])) / np.linalg.norm(u_in + np.array([1.0, 0.0]))


def rot(v, a):
    return np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])


n1 = rot(n0, THETA)                            # the normal of the mirror after it has turned
back = 2 * np.dot(np.array([1.0, 0.0]), n1) * n1 - np.array([1.0, 0.0])    # the direction of the light that comes back
dev = math.degrees(math.atan2(back[1], back[0]) - math.atan2(u_in[1], u_in[0]))
assert abs(dev - 12.0) < 1e-9                  # the light turns by twice the angle of the mirror
S2 = back * np.linalg.norm(S)

ALT = ("A slit S on the upper left sends light to a small plane mirror R in the middle, which turns about its centre. "
       "R sends the light to the right, a distance L, to a curved mirror M, which sends it straight back. By then R "
       "has turned a little, drawn dashed, and the returning light goes back not to S but to a point S prime beside "
       "it. The angle between the two returning directions is marked two theta.")


@figure("e3-01-foucault", size=(FULL * 0.85, 1.9), alt=ALT)
def foucault(c):
    c.view(-3.9, 4.8, -0.9, 1.75)
    t = np.array([-n0[1], n0[0]])
    c.segment(-0.35 * t, 0.35 * t, width=2.2)
    t1 = np.array([-n1[1], n1[0]])
    c.segment(-0.35 * t1, 0.35 * t1, width=style.VECTOR, dash="dashed")
    c.label(-0.35 * t, "R", pos="below")
    c.arc((0.0, 0.0), 4.2, -9, 9, color="ink", width=2.2)
    c.label((4.2, 0.6), "M", pos="right")
    c.point(S, "S", pos="above left")
    c.point(S2, "S'", pos="below left", color="accent")
    c.arrow(S, 0.45 * S, color="ink", width=style.VECTOR)
    c.segment(0.45 * S, (0.0, 0.0), color="ink", width=style.VECTOR)
    c.arrow((0.1, 0.06), (2.4, 0.06), color="ink", width=style.VECTOR)
    c.arrow((4.1, -0.06), (1.8, -0.06), color="accent", width=style.VECTOR)
    c.arrow((0.0, 0.0), 0.6 * S2, color="accent", width=style.VECTOR)
    c.segment(0.6 * S2, S2, color="accent", width=style.VECTOR)
    c.angle((0.0, 0.0), S, S2, r"2\theta", r=60.0)
    c.label((2.1, -0.06), "L", pos="below")
    c.text((0.0, 0.4), "turning mirror", pos="above")
