"""M2, Chapter 11, fig:wsp-membrane-patch. The forces on a small patch dx by dy of a stretched membrane. (a) In
space: the tension per length S pulls each edge along the surface, outward and at right angles to the edge, with a
force S dy on the edges at x and x + dx and S dx on the edges at y and y + dy. The patch is part of a dome,
z = 0.6 - 0.45 ((x - 1/2)^2 + (y - 1/2)^2), so every pull tilts down. (b) The cut at fixed y: the pulls S dy at x and
x + dx along the tangents, and their vertical parts S dy (dz/dx), which differ because the slope changes."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib.space import Camera

from _m2_11d import rect_quads, surface


def z(x, y):
    return 0.6 - 0.45 * ((x - 0.5) ** 2 + (y - 0.5) ** 2)


def dzdx(x, y):
    return -0.9 * (x - 0.5)


ALT = ("Left: a small curved patch of a stretched membrane, seen in space, with sides dx and dy. An arrow pulls on "
       "the middle of each edge, along the surface and outward. The arrows on the two edges of length dy are marked "
       "S dy, and those on the two edges of length dx are marked S dx. All four arrows tilt a little downward, "
       "because the patch is curved like a dome. Right: a cut through the patch. The curve of the membrane goes from "
       "x to x plus dx. At each end a force S dy pulls along the curve. Its vertical part is S dy times the slope, "
       "and the two vertical parts are not equal, so a net vertical force is left.")

CAM = Camera(azimuth=-62, elevation=24, target=(0.5, 0.5, 0.5))


def P(p):
    return CAM.project(np.asarray(p, float))


@figure("m2-11-membrane-patch", size=(FULL, 2.3), panels=2, ratios=(1, 1.1), share=False, alt=ALT)
def patch(a, b):
    # (a) the patch in space
    quads, zs = rect_quads(z, 1.0, 1.0, 12, 12)
    surface(a, CAM, quads, [1.0] * len(zs), edge="white", ewidth=0.2)
    for edge in (lambda t: (t, 0), lambda t: (1, t), lambda t: (t, 1), lambda t: (0, t)):
        pts = [edge(t) for t in np.linspace(0, 1, 30)]
        a.path([P((x, y, z(x, y))) for x, y in pts], color="ink", width=0.9)
    L = 0.55
    for (x, y), d, lab, pos in (((1, 0.5), (1, 0), "S\\,\\mathrm{d}y", "right"), ((0, 0.5), (-1, 0), "S\\,\\mathrm{d}y", "left"),
                                ((0.5, 1), (0, 1), "S\\,\\mathrm{d}x", "above"), ((0.5, 0), (0, -1), "S\\,\\mathrm{d}x", "below")):
        p = np.array([x, y, z(x, y)])
        slope = -0.9 * ((x - 0.5) * d[0] + (y - 0.5) * d[1])      # dz along the outward direction d
        t = np.array([d[0], d[1], slope])
        t = t / np.linalg.norm(t)
        a.arrow(P(p), P(p + L * t), color="accent", width=style.VECTOR, label=lab, pos=pos)
    a.label(P((0.22, 0, z(0.22, 0))), "\\mathrm{d}x", pos="below", gap=3)          # outside the patch, by its edges
    a.label(P((1, 0.2, z(1, 0.2))), "\\mathrm{d}y", pos="below right", gap=2)
    a.caption = "a patch in space"
    # (b) the cut at fixed y, with the slope drawn larger: Z = 0.9 - 0.5 (X - 1.2)^2 in the units of the drawing
    def cut(x):
        return 0.9 - 0.5 * (x - 1.2) ** 2
    xs = np.linspace(0.0, 2.4, 80)
    b.path([(x, cut(x)) for x in xs], color="muted", width=style.VECTOR, dash="dashed")
    x0, x1 = 0.5, 1.9
    xs = np.linspace(x0, x1, 60)
    b.path([(x, cut(x)) for x in xs], color="ink", width=style.CURVE)
    F, base = 0.9, -0.35
    for x, sign, lab in ((x0, -1, "x"), (x1, 1, "x + \\mathrm{d}x")):
        p = np.array([x, cut(x)])
        m = -1.0 * (x - 1.2)
        t = np.array([sign * 1.0, m * sign]) / math.hypot(1, m)
        q = p + F * t
        b.arrow(p, q, color="accent", label="S\\,\\mathrm{d}y", pos="below", at=1.0)
        b.path([(q[0], p[1]), q], color="accent", width=style.CTRL, dash="dashed")
        b.path([p, (q[0], p[1])], color="mutedtext", width=style.CONSTR, dash="dotted")
        b.path([(p[0], base), p], color="mutedtext", width=style.CONSTR, dash="dotted")
        b.label((p[0], base), lab, pos="below", gap=2)
        if sign > 0:
            b.label((q[0], 0.5 * (p[1] + q[1])), "S\\,\\mathrm{d}y\\,\\frac{\\partial z}{\\partial x}", pos="right",
                    gap=3, color="accent")
    b.path([(-0.3, base), (2.75, base)], color="ink", width=style.AXIS, arrow="->")
    b.label((2.75, base), "x", pos="right", gap=3)
    b.caption = "the cut at fixed $y$"
