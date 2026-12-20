"""E1, Chapter 2, fig:efl-ring-axis. The field of a ring of radius R and charge Q at the point P on its axis, at the
distance z. The ring is seen at a slant, as an ellipse. The element dq at the top gives dE along the line from dq to
P; the element at the bottom gives the mirror image. The parts across the axis cancel; the parts along the axis add,
each dE cos(alpha) with cos(alpha) = z/r."""

import math

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("A ring of charge seen at a slant, with its axis drawn horizontally through its centre. A point P lies on the "
       "axis at a distance z to the right. A piece dq at the top of the ring and a piece at the bottom each send an "
       "arrow dE to P, one pointing down and to the right and one up and to the right. Their parts across the axis "
       "cancel, and their parts along the axis add.")

R, Z = 1.6, 3.0
DE = 1.0      # the drawn length of each dE


@figure("e1-02-ring-axis", size=(WIDE, 2.4), alt=ALT)
def ring(c):
    c.view(-1.2, 5.6, -2.1, 2.1)
    t = np.linspace(0, 2 * math.pi, 200)
    pts = np.stack([0.45 * np.cos(t), R * np.sin(t)], axis=1)
    c.path(pts, color="accent", width=2.0, closed=True)
    c.path([(-0.9, 0), (5.2, 0)], color="muted", width=0.5, arrow="->")
    c.label((5.2, 0), "z", pos="right", gap=2)
    p = np.array([Z, 0.0])
    c.point(p, label="P", pos="below right")
    c.point((0, 0), color="muted", r=1.2)
    for sign in (1, -1):
        e = np.array([0.0, sign * R])
        c.path([(0.0, sign * R - 0.12 * sign), (0.0, sign * R + 0.12 * sign)], color="ink", width=4.0, layer=3)
        c.segment(e, p, color="muted", width=0.4)
        d = (p - e) / np.linalg.norm(p - e)
        v = DE * d
        c.arrow(p, p + v, label=r"\mathrm{d}\mathbf{E}", pos="below right" if sign > 0 else "above right")
        c.helper(p + np.array([v[0], 0.0]), p + v)
    c.label((0.0, R), r"\mathrm{d}q", pos="above left", gap=4)
    c.segment((0, 0), (0, R), color="muted", width=0.4, dash="dashed")
    c.label((0.0, R / 2), "R", pos="left", gap=3)
    c.label((Z / 2, R / 2), "r", pos="above right", gap=2)
    c.brace((Z, -0.1), (0.05, -0.1), label="z")
    c.angle(p, (0.0, R), (0.0, 0.0), label=r"\alpha", r=24)
    # the sum of the two drawn arrows: the parts across the axis cancel and the parts along it add
    c.arrow(p, p + np.array([2 * v[0], 0.0]), color="accent", width=1.2)
    assert abs(2 * v[0] - 2 * DE * Z / math.hypot(Z, R)) < 1e-12
