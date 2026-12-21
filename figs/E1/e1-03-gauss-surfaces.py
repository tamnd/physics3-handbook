"""E1, Chapter 3, fig:gau-gauss-surfaces. The three Gaussian surfaces of the chapter, in space. (a) A sphere of
radius r round a ball of charge: E is along the normal and the same size everywhere on it. (b) A cylinder of radius r
and length L round a long line of charge: E is along the normal on the side, and along the end faces, so they have
no flux. (c) A short cylinder, a pillbox of end area A, across a plane of charge: E is along the normal on the two
ends, and along the side."""

import math

import numpy as np
from _e1_03 import circle3, draw3, sphere3

from phb.figlib import FULL, figure, style

ALT = ("(a) A small charged ball inside a larger dashed sphere of radius r, with field arrows pointing out through "
       "the sphere. (b) A long vertical line of charge inside a dashed cylinder of radius r and length L, with field "
       "arrows pointing straight out through its side. (c) A flat sheet of charge with a short dashed cylinder "
       "across it; field arrows point up through its top face and down through its bottom face.")


def cylinder(c, z0, z1, r, color="accent"):
    for z in (z0, z1):
        draw3(c, circle3((0, 0, z), r, (0, 0, 1)), (0, 0, z), color=color, width=style.VECTOR,
              front="dashed", back="hidden")
    side = c.camera.right
    for s in (1, -1):
        c.path([s * r * side + np.array([0, 0, z0]), s * r * side + np.array([0, 0, z1])], color=color,
               width=style.VECTOR, dash="dashed")


@figure("e1-03-gauss-surfaces", size=(FULL, 2.3), panels=3, view=(-60, 18), alt=ALT)
def surfaces(a, b, c):
    o = np.zeros(3)
    a.circle(a.P(o), 0.5, color="accent", width=style.VECTOR, fill="accent!35")
    sphere3(a, o, 1.2, color="accent", dash="dashed")
    for d in ((1, 0, 0.15), (-0.3, -1, 0.2), (0, 0, 1), (-1, 0.4, -0.3), (0.5, -0.6, -0.8), (0.2, 1, 0.1)):
        u = np.array(d, float) / np.linalg.norm(d)
        a.path([1.2 * u, 1.75 * u], color="ink", width=style.VECTOR, arrow="->")
    a.label(a.P(o) + np.array([0.9, -0.85]), "r", pos="below right", color="accent")
    a.label((0, 0, 1.75), r"\mathbf{E}", pos="above right", gap=4)
    a.caption = "sphere"

    b.path([(0, 0, -1.6), (0, 0, 1.6)], color="accent", width=2.2)
    cylinder(b, -0.8, 0.8, 0.55)
    for k in range(6):
        ph = 2 * math.pi * (k + 0.25) / 6
        for z in (-0.4, 0.4):
            u = np.array([math.cos(ph), math.sin(ph), 0])
            if abs(u @ b.camera.eye) > 0.8:  # nearly along the line of sight, it would look like an inward arrow
                continue
            b.path([0.55 * u + [0, 0, z], 1.1 * u + [0, 0, z]], color="ink", width=style.VECTOR, arrow="->")
    side = b.camera.right
    b.label(0.55 * side + np.array([0, 0, 0.0]), "L", pos="right", color="accent")
    b.label((0, 0, 1.6), r"\lambda", pos="right", color="accent")
    b.caption = "cylinder"

    s = 1.3
    c.polygon3([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], fill="accent", k=0.7, opacity=0.85,
               edge="accent")
    cylinder(c, -0.45, 0.45, 0.45)
    for x, y in ((0.0, 0.0), (0.22, 0.12), (-0.2, -0.15)):
        c.path([(x, y, 0.45), (x, y, 1.0)], color="ink", width=style.VECTOR, arrow="->")
        c.path([(x, y, -0.45), (x, y, -1.0)], color="ink", width=style.VECTOR, arrow="->")
    c.label((-0.2, -0.15, 1.0), r"\mathbf{E}", pos="left", gap=4)
    c.label((s, s, 0), r"\sigma", pos="right", color="accent")
    c.label(0.45 * c.camera.right + np.array([0, 0, 0.45]), "A", pos="above right", color="accent")
    c.caption = "pillbox"
