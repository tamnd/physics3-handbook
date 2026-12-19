"""E1, Chapter 8, fig:bsv-loop-axis. The field on the axis of a loop, seen from the side: the loop of radius R is a
thin ellipse, its top element has the current out of the page and its bottom element into the page. At P, at the
distance z on the axis, the element at the top gives dB1 at right angles to r1 (dl x r for dl out of the page and
r = (z, -R) is along (R, z)), the bottom one gives dB2 along (R, -z). Their parts across the axis cancel; the parts
along the axis add (assert). The angle alpha is between r and the axis."""

import math

import numpy as np
from _e1_08 import wire_in, wire_out

from phb.figlib import FULL, figure, style

R, Z = 1.0, 1.9
P = np.array([Z, 0.0])
TOP, BOT = np.array([0.0, R]), np.array([0.0, -R])
D1 = np.array([R, Z]) / math.hypot(R, Z)
D2 = np.array([R, -Z]) / math.hypot(R, Z)
assert abs(float(np.dot(P - TOP, D1))) < 1e-12 and abs((D1 + D2)[1]) < 1e-12
L = 0.75

ALT = ("A loop drawn as a thin upright ellipse, with a dot in a circle at its top and a cross in a circle at its "
       "bottom. A horizontal dashed axis goes through its centre to a point P at the distance z. Lines r go from the "
       "top and the bottom of the loop to P, at the angle alpha to the axis. At P two arrows dB1 and dB2 point up and "
       "to the right and down and to the right, each at right angles to its own r. Their sum points along the axis.")


@figure("e1-08-loop-axis", size=(FULL, 2.4), alt=ALT)
def loopaxis(c):
    t = np.linspace(0, 2 * math.pi, 121)
    c.path(np.stack([0.22 * np.cos(t), R * np.sin(t)], axis=1), color="ink", width=style.CURVE, closed=True)
    c.segment((-0.8, 0), (Z + 1.3, 0), color="muted", width=style.CTRL, dash="dashed")
    c.label((Z + 1.3, 0), "z", pos="right", gap=3)
    wire_out(c, TOP, r=0.11, label=r"I\,\mathrm{d}\boldsymbol{\ell}", pos="above left")
    wire_in(c, BOT, r=0.11)
    c.segment(TOP, P, color="ink", width=style.CTRL)
    c.segment(BOT, P, color="ink", width=style.CTRL)
    c.label((0.5 * Z, 0.5 * R), r"\mathbf{r}", pos="above right", gap=2)
    c.label((0.5 * Z, -0.5 * R), r"\mathbf{r}", pos="below right", gap=2)
    c.arrow(P, P + L * D1, color="accent", width=style.VECTOR, label=r"\mathrm{d}\mathbf{B}_1", pos="above")
    c.arrow(P, P + L * D2, color="accent", width=style.VECTOR, label=r"\mathrm{d}\mathbf{B}_2", pos="below")
    c.helper(P + L * D1, P + L * (D1 + D2))
    c.helper(P + L * D2, P + L * (D1 + D2))
    c.arrow(P, P + L * (D1 + D2), color="accent", width=style.CURVE)
    c.right_angle(P, TOP, P + D1)
    c.angle(P, TOP, (-1, 0), r"\alpha", r=26)
    c.brace((-0.35, 0.0), (-0.35, R), "R")
    c.point(P, "P", pos="below left")
