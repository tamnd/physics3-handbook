"""E3, Chapter 3, fig:lns-concave. A concave mirror with |R| = 0.50 m (R = -0.50 m), so f = 0.25 m; lengths in m, the
vertex at x = 0, the centre C at x = -0.50 and the focal point F at x = -0.25, in front (left).
(a) Parallel rays at the heights 0.06 and 0.12 m above and below the axis, reflected by the exact law of
reflection at the sphere. They cross the axis within 0.008 m of F (asserted), the farther ones a little nearer the mirror.
(b) The shaving mirror: a face, the arrow O 0.06 m tall, at s_o = 0.15 m gives the virtual image I at s_i = -0.375 m,
behind the mirror, with m = +2.5 (asserted). The ray parallel to the axis reflects (at the plane of the vertex, the
paraxial rule) through F; the ray along the line from C through the top of O meets the mirror along the normal and goes
straight back. Their lines drawn back (dashed) meet at the top of I (asserted).
"""

import math

import numpy as np

from _e3_03 import W, axis, hit_sphere, magnification, obj, ray, thin_image
from phb.figlib import figure, style

R = 0.50
F = R / 2
C = np.array([-R, 0.0])
SO, H = 0.15, 0.06
SI = thin_image(SO, F)
M = magnification(SO, SI)
assert abs(F - 0.25) < 1e-12 and abs(SI + 0.375) < 1e-9 and abs(M - 2.5) < 1e-9

ALT = ("Two drawings of a concave mirror, curved like the inside of a spoon, with its centre C on the left and the "
       "focal point F halfway between C and the mirror. (a) Four rays parallel to the axis come from the left, reflect "
       "at the mirror and meet at F. (b) A face O stands between F and the mirror. Two rays from its top reflect and "
       "spread back to the left. Dashed lines continue them behind the mirror, where they meet at the top of a larger "
       "upright image I.")


def mirror(c, half):
    """The concave mirror: an arc of the circle about C, up to the height `half`, with a thin tint on its back."""
    a = math.degrees(math.asin(half / R))
    t = np.radians(np.linspace(-a, a, 61))
    front = np.stack([C[0] + R * np.cos(t), C[1] + R * np.sin(t)], axis=1)
    back = np.stack([C[0] + (R + 0.018) * np.cos(t), C[1] + (R + 0.018) * np.sin(t)], axis=1)
    c.region(list(front) + list(back[::-1]), color="muted", k=0.6)
    c.path(front, color="ink", width=style.CURVE)


def reflect(d, n):
    d = np.asarray(d, float)
    return d - 2 * float(np.dot(d, n)) * n


def meet(p1, d1, p2, d2):
    """The point where the lines p1 + t d1 and p2 + u d2 cross."""
    A = np.array([d1, -np.asarray(d2)]).T
    t, _ = np.linalg.solve(A, np.asarray(p2) - np.asarray(p1))
    return np.asarray(p1) + t * np.asarray(d1)


@figure("e3-03-concave", size=(W(1.0), 1.6), panels=2, ratios=(60, 98), alt=ALT)
def concave(a, b):
    # (a) parallel rays
    axis(a, -0.56, 0.05)
    mirror(a, 0.155)
    for h in (0.06, 0.12, -0.06, -0.12):
        p0 = np.array([-0.45, h])
        q = hit_sphere(p0, (1.0, 0.0), C, R, far=True)
        d = reflect((1.0, 0.0), (q - C) / R)
        x_cross = q[0] - q[1] * d[0] / d[1]
        assert -F - 1e-9 < x_cross < -F + 0.008
        end = q + (-0.40 - q[0]) / d[0] * d
        ray(a, p0, q, width=style.VECTOR, at=0.45)
        ray(a, q, end, width=style.VECTOR, at=0.3)
    a.point(C, "C", pos="below")
    a.point((-F, 0.0))
    a.label((-F, 0.0), "F", pos=90, gap=3.0)
    a.caption = "parallel rays"

    # (b) the shaving mirror
    axis(b, -0.56, 0.43)
    mirror(b, 0.125)
    p = np.array([-SO, H])
    top = np.array([-SI, M * H])
    # the ray parallel to the axis, turned at the plane of the vertex, goes through F
    q1 = np.array([0.0, H])
    d1 = np.array([-F, 0.0]) - q1
    d1 /= np.linalg.norm(d1)
    # the ray along the line from C through the top of O meets the mirror along the normal
    u = (p - C) / np.linalg.norm(p - C)
    q2 = C + R * u
    assert np.allclose(meet(q1, d1, q2, u), top, atol=1e-9)
    ray(b, p, q1, width=style.VECTOR, at=0.3)
    ray(b, q1, q1 + (-0.45 - q1[0]) / d1[0] * d1, width=style.VECTOR, at=0.82)
    b.segment(C, p, color="muted", width=style.CONSTR, dash="dotted")
    ray(b, p, q2, width=style.VECTOR, at=0.7)
    ray(b, q2, q2 + (-0.45 - q2[0]) / u[0] * u, width=style.VECTOR, at=0.75)
    b.segment(q1, top, color="muted", width=style.CTRL, dash="dashed")
    b.segment(q2, top, color="muted", width=style.CTRL, dash="dashed")
    obj(b, -SO, H)
    obj(b, -SI, M * H, virtual=True)
    b.label((-SO, 0.0), "O", pos="below")
    b.label((-SI, 0.0), "I", pos="below")
    b.point(C, "C", pos="below")
    b.point((-F, 0.0), "F", pos="below right")
    b.caption = "shaving mirror"
