"""M3, Chapter 1, fig:cns-torus. The configuration space of the double pendulum. (a) The square of the angles
theta_1 (across) and theta_2 (up), each from -pi to pi, with the marks of the edges that are glued: one arrow on the
left and right edges, two on the top and bottom. A path in the accent leaves through the right edge and comes back
through the left. (b) The torus that the gluing makes, drawn as shaded patches in depth order (a painter's
algorithm), with the same path once round the long way; theta_1 runs round the long way and theta_2 round the tube.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib.space import Camera

RB, RT = 1.0, 0.42                 # the radius of the ring and of the tube
CAM = Camera(-90.0, 32.0)
LIGHT = np.array([-0.4, -0.6, 0.7]) / np.linalg.norm([-0.4, -0.6, 0.7])
NU, NV = 48, 20                    # patches round the long way and round the tube
V_PATH = 0.9                       # theta_2 of the path, radians


def torus(u, v, out=0.0):
    r = RB + (RT + out) * math.cos(v)
    return np.array([r * math.cos(u), r * math.sin(u), (RT + out) * math.sin(v)])


def normal(u, v):
    return np.array([math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)])


def path_a(t):
    """The path in the square: theta_1 from -pi to pi, theta_2 a gentle wave about V_PATH."""
    return np.array([t, V_PATH + 0.35 * math.sin(2 * t)])


ALT = ("(a) A square with the angle theta 1 across and theta 2 up, each from minus pi to pi. The left and right "
       "edges carry one arrow each, the top and bottom edges two arrows each. A wavy path crosses the square from "
       "the left edge to the right edge. (b) A shaded ring-shaped surface, a torus, seen from above at a slant, "
       "with a closed loop that goes once round it the long way.")


@figure("m3-01-torus", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def configuration(a, b):
    a.view(-4.4, 4.2, -4.0, 3.9)
    p = math.pi
    a.polygon([(-p, -p), (p, -p), (p, p), (-p, p)], color="ink", width=style.CURVE, fill=tint("muted", 0.9))
    for x in (-p, p):                                   # one arrow on the left and the right edges
        a.arrow((x, -0.35), (x, 0.35), color="ink", width=style.VECTOR)
    for y in (-p, p):                                   # two arrows on the top and the bottom edges
        a.arrow((-0.55, y), (0.05, y), color="ink", width=style.VECTOR)
        a.arrow((-0.05, y), (0.55, y), color="ink", width=style.VECTOR)
    for t, name in ((-p, r"-\pi"), (p, r"\pi")):
        a.label((t, -p), name, pos="below", gap=3, tick=True)
        a.label((-p, t), name, pos="left", gap=3, tick=True)
    a.label((p, -p), r"\theta_1", pos="below right", gap=6)
    a.label((-p, p), r"\theta_2", pos="above left", gap=4)
    pts = np.array([path_a(t) for t in np.linspace(-p, p, 200)])
    a.curve(pts, color="accent")
    a.point(pts[0], color="accent")
    a.point(pts[-1], color="accent")
    a.caption = "the square"

    b.view(-1.6, 1.6, -1.1, 1.1)
    items = []
    du, dv = 2 * math.pi / NU, 2 * math.pi / NV
    for i in range(NU):
        for j in range(NV):
            u0, v0 = i * du, j * dv
            quad = [torus(u0, v0), torus(u0 + du, v0), torus(u0 + du, v0 + dv), torus(u0, v0 + dv)]
            n = normal(u0 + du / 2, v0 + dv / 2)
            if n @ CAM.eye < -0.05:                     # a patch that faces away is hidden by the front ones
                continue
            shade = 0.55 + 0.4 * max(0.0, float(n @ LIGHT))
            depth = float(CAM.depth(torus(u0 + du / 2, v0 + dv / 2)))
            items.append((depth, "quad", quad, shade, i, j))
    # the path once round the long way, a little above the surface so that it lies on top
    for i in range(NU * 2):
        u0, u1 = i * math.pi / NU, (i + 1) * math.pi / NU
        v0 = path_a(u0 - math.pi)[1]
        v1 = path_a(u1 - math.pi)[1]
        q0, q1 = torus(u0, v0, 0.01), torus(u1, v1, 0.01)
        depth = float(CAM.depth((q0 + q1) / 2)) + 0.02
        items.append((depth, "path", [q0, q1], 0.0, i, 0))
    items.sort(key=lambda it: it[0])
    for _, kind, pts3, shade, i, j in items:
        pts2 = [CAM.project(q) for q in pts3]
        if kind == "quad":
            b.path(pts2, color=None, closed=True, fill=tint("muted", shade))
            if i % 4 == 0:                              # a few lines round the tube
                b.path([pts2[0], pts2[3]], color="muted", width=style.CONSTR)
            if j % 5 == 0:                              # and a few round the long way
                b.path([pts2[0], pts2[1]], color="muted", width=style.CONSTR)
        else:
            b.path(pts2, color="accent", width=style.CURVE)
    b.caption = "the torus"
