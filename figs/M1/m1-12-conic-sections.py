"""M1, Chapter 12, fig:conic-sections. The four kinds of orbit are the four cuts of a double cone by a plane.

A double cone with its axis upright and a half-angle of 30 degrees, cut by four planes: (a) at right angles to the
axis, a circle; (b) tilted by less than the slope of the cone, an ellipse; (c) parallel to one line of the cone, a
parabola; (d) steeper than the cone, a hyperbola with one branch on each half of the cone. The cut is the set of
points t g(phi) of the cone, g = (tan 30 deg cos phi, tan 30 deg sin phi, 1), with n . t g = d. The program checks
that each computed point lies on its plane and on the cone.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALPHA = math.radians(30)
TA = math.tan(ALPHA)
H = 1.4
# (normal, offset, name): the plane n . x = d
PLANES = [
    (np.array([0.0, 0.0, 1.0]), 0.8, "circle"),
    (np.array([0.0, -math.sin(math.radians(35)), math.cos(math.radians(35))]), 0.5, "ellipse"),
    (np.array([-math.cos(ALPHA), 0.0, math.sin(ALPHA)]), 0.3, "parabola"),
    (np.array([-1.0, 0.0, 0.0]), -0.25, "hyperbola"),
]


def cut(n, d, m=721):
    """The branches of the cut as lists of 3D points with |z| <= H."""
    out, cur = [], []
    for phi in np.linspace(0, 2 * math.pi, m):
        g = np.array([TA * math.cos(phi), TA * math.sin(phi), 1.0])
        den = n @ g
        t = d / den if abs(den) > 1e-9 else 1e9
        if abs(t) <= H:
            p = t * g
            assert abs(n @ p - d) < 1e-9 and abs(math.hypot(p[0], p[1]) - abs(p[2]) * TA) < 1e-9
            cur.append(p)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    # a closed curve that wraps through phi = 0 comes as two pieces: join them
    if len(out) > 1 and np.allclose(out[0][0], out[-1][-1], atol=1e-6):
        out = [out[-1] + out[0]] + out[1:-1]
    return out


def plane_patch(n, d, s=1.0):
    u = np.cross(n, [0, 1, 0]) if abs(n[1]) < 0.9 else np.cross(n, [1, 0, 0])
    u = u / np.linalg.norm(u)
    v = np.cross(n, u)
    p0 = d * n
    if n[0] < -0.99:
        p0 = d * n
    return [p0 + s * (a * u + b * v) for a, b in ((-1, -1.2), (1, -1.2), (1, 1.2), (-1, 1.2))]


ALT = ("Four drawings of the same double cone, two cones joined tip to tip. In each a plane cuts the cone. A flat "
       "plane gives a circle, a tilted plane gives an ellipse, a plane as steep as the side of the cone gives a "
       "parabola, and an upright plane gives a hyperbola with one part on the upper cone and one on the lower cone.")


@figure("m1-12-conic-sections", size=(FULL, 2.0), panels=4, view=(-62, 16), alt=ALT)
def conic_sections(*cs):
    for c, (n, d, name) in zip(cs, PLANES):
        for z in (-H, H):
            th = np.linspace(0, 2 * math.pi, 120)
            c.path([(abs(z) * TA * math.cos(t), abs(z) * TA * math.sin(t), z) for t in th], color="muted",
                   width=style.CONSTR)
        for phi in np.linspace(0, 2 * math.pi, 9)[:-1]:
            g = np.array([TA * math.cos(phi), TA * math.sin(phi), 1.0])
            c.path([-H * g, H * g], color="light", width=style.CONSTR)
        c.path([(H * TA * math.cos(math.radians(-62 + 90)), H * TA * math.sin(math.radians(-62 + 90)), H),
                (-H * TA * math.cos(math.radians(-62 + 90)), -H * TA * math.sin(math.radians(-62 + 90)), -H)],
               color="muted", width=style.CONSTR)
        c.path([(-H * TA * math.cos(math.radians(-62 + 90)), -H * TA * math.sin(math.radians(-62 + 90)), H),
                (H * TA * math.cos(math.radians(-62 + 90)), H * TA * math.sin(math.radians(-62 + 90)), -H)],
               color="muted", width=style.CONSTR)
        size = 1.05 if name != "hyperbola" else 1.15
        c.polygon3(plane_patch(n, d, size), fill="accent", k=0.85, opacity=0.45, edge="muted")
        for br in cut(n, d):
            c.path(br, color="accent", width=style.CURVE)
        c.caption = name
