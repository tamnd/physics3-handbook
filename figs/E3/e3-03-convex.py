"""E3, Chapter 3, fig:lns-convex. A convex mirror with f = -0.60 m (R = +1.20 m); lengths in m, the vertex at x = 0,
F at x = 0.60 and C at x = 1.20, behind the mirror (right). Not to scale: the object O, 0.30 m tall, stands at 1.5 m
instead of the 10 m of ex:lns-car-mirror. The ray parallel to the axis meets the mirror and leaves along the line from F;
the ray aimed at C meets the mirror along the normal and comes straight back. Their lines drawn back (dashed) meet at the
top of the image I, upright and smaller, between the mirror and F. That point lies within 0.02 m of the paraxial image,
s_i = -0.43 m and m = +0.29 (asserted).
"""

import math

import numpy as np

from _e3_03 import W, axis, hit_sphere, magnification, obj, ray, thin_image
from phb.figlib import figure, style

FL = -0.60
R = -2 * FL
C = np.array([R, 0.0])
FP = np.array([-FL, 0.0])
SO, H = 1.5, 0.30
SI = thin_image(SO, FL)
M = magnification(SO, SI)
assert abs(R - 1.20) < 1e-12 and SI < 0 and 0 < M < 1
assert round(SI, 2) == -0.43 and round(M, 2) == 0.29

ALT = ("A convex mirror, curved like the back of a spoon, with its focal point F and its centre C behind it, on the "
       "right. An object arrow O stands on the left. A ray from its top parallel to the axis reflects up and to the "
       "left, as if it came from F. A ray aimed at C comes straight back. Dashed lines continue both behind the mirror, "
       "where they meet at the top of a small upright image I between the mirror and F. Not to scale.")


def mirror(c, half):
    """The convex mirror: an arc of the circle about C up to the height `half`, with a thin tint on its back."""
    a = math.degrees(math.asin(half / R))
    t = np.radians(np.linspace(180 - a, 180 + a, 61))
    front = np.stack([C[0] + R * np.cos(t), C[1] + R * np.sin(t)], axis=1)
    back = np.stack([C[0] + (R - 0.035) * np.cos(t), C[1] + (R - 0.035) * np.sin(t)], axis=1)
    c.region(list(front) + list(back[::-1]), color="muted", k=0.6)
    c.path(front, color="ink", width=style.CURVE)


def meet(p1, d1, p2, d2):
    A = np.array([d1, -np.asarray(d2)]).T
    t, _ = np.linalg.solve(A, np.asarray(p2) - np.asarray(p1))
    return np.asarray(p1) + t * np.asarray(d1)


@figure("e3-03-convex", size=(W(0.85), 1.6), alt=ALT)
def convex(c):
    axis(c, -1.7, 1.42)
    mirror(c, 0.42)
    p = np.array([-SO, H])
    q1 = hit_sphere(p, (1.0, 0.0), C, R)
    d1 = (q1 - FP) / np.linalg.norm(q1 - FP)
    u = (C - p) / np.linalg.norm(C - p)
    q2 = hit_sphere(p, u, C, R)
    nrm = (q2 - C) / R
    assert abs(abs(float(np.dot(u, nrm))) - 1) < 1e-12
    top = meet(q1, d1, q2, u)
    assert np.hypot(top[0] + SI, top[1] - M * H) < 0.02 and 0 < top[0] < FP[0]
    ray(c, p, q1, width=style.VECTOR)
    ray(c, q1, q1 + (-0.5 - q1[0]) / d1[0] * d1, width=style.VECTOR, at=0.5)
    ray(c, p, q2, width=style.VECTOR, at=0.3)
    ray(c, q2, p, width=style.VECTOR, at=0.35)
    c.segment(q1, FP, color="muted", width=style.CTRL, dash="dashed")
    c.segment(q2, C, color="muted", width=style.CTRL, dash="dashed")
    obj(c, -SO, H)
    obj(c, top[0], top[1], virtual=True)
    c.label((-SO, 0.0), "O", pos="below")
    c.label((top[0], 0.0), "I", pos="below")
    c.point(FP, "F", pos="below")
    c.point(C, "C", pos="below")
    c.text((-1.7, -0.14), "not to scale", pos="below right")
