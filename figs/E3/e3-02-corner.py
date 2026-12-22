"""E3, Chapter 2, fig:rfr-corner. (a) Two mirrors at 90 degrees: a ray that meets both leaves antiparallel to the ray
that came in (asserted). (b) A corner cube: three mirrors at right angles, drawn in an oblique view; the path is
traced by reflecting one component of the direction at each mirror, and the ray leaves along -u (asserted).
"""

import numpy as np

from _e3_02 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. (a) Two mirrors meet at a right angle, like the inside of a corner. A ray comes in from the upper "
       "right, reflects at one mirror and then at the other, and goes back out parallel to the way it came in. (b) "
       "The inside corner of a box: three mirrors at right angles to one another. A ray comes in, reflects once at "
       "each mirror, and goes back out parallel to the incoming ray.")


def trace2(p, u):
    pts = [p]
    for _ in range(2):
        ts = [(-p[i] / u[i], i) for i in range(2) if u[i] < 0]
        t, i = min(ts)
        p = p + t * u
        u = u.copy()
        u[i] = -u[i]
        pts.append(p)
    return pts, u


def trace3(p, u):
    pts = [p]
    for _ in range(3):
        ts = [(-p[i] / u[i], i) for i in range(3) if u[i] < 0]
        t, i = min(ts)
        p = p + t * u
        u = u.copy()
        u[i] = -u[i]
        pts.append(p)
    return pts, u


def obl(p):
    return np.array([p[0] - 0.5 * p[2], p[1] - 0.38 * p[2]])


@figure("e3-02-corner", size=(W(1.0), 2.0), panels=2, alt=ALT)
def corner(a, b):
    a.view(-0.5, 3.0, -0.5, 3.25)
    ph.surface(a, (0.0, 2.6), (0.0, 0.0))
    ph.surface(a, (0.0, 0.0), (2.8, 0.0))
    a.right_angle((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))
    u0 = np.array([-1.0, -1.25])
    u0 /= np.linalg.norm(u0)
    h1 = np.array([0.0, 1.7])
    start = h1 - 1.9 * u0
    pts, u = trace2(start, u0)
    assert np.allclose(u, -u0) and all(q[0] >= -1e-9 and q[1] >= -1e-9 for q in pts)
    ray(a, pts[0], pts[1])
    ray(a, pts[1], pts[2])
    ray(a, pts[2], pts[2] + 2.0 * u)
    a.caption = "two mirrors at a right angle"

    b.view(-1.1, 2.0, -0.9, 1.6)
    L = 1.3
    faces = [[(0, 0, 0), (L, 0, 0), (L, L, 0), (0, L, 0)],
             [(0, 0, 0), (0, L, 0), (0, L, L), (0, 0, L)],
             [(0, 0, 0), (0, 0, L), (L, 0, L), (L, 0, 0)]]
    for f, k in zip(faces, (0.85, 0.75, 0.65), strict=True):
        b.region([obl(np.array(q, float)) for q in f], color="muted", k=k, edge="ink", width=style.CTRL)
    u0 = -np.ones(3) / np.sqrt(3.0)
    p0 = L * np.array([0.8, 0.5, 0.2]) - 1.2 * u0
    pts, u = trace3(p0, u0)
    assert np.allclose(u, -u0)
    assert all(-1e-9 <= c <= L for q in pts[1:] for c in q)
    q2 = [obl(q) for q in pts]
    ray(b, q2[0], q2[1], width=style.VECTOR)
    for i in (1, 2):
        b.segment(q2[i], q2[i + 1], color="accent", width=style.VECTOR)
    ray(b, q2[3], obl(pts[3] + 1.9 * u), width=style.VECTOR)
    for q in q2[1:]:
        b.point(q, r=1.6, color="accent")
    b.caption = "a corner cube"
