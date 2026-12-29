"""M3, Chapter 8, fig:gyr-angles. The Euler angles on the model top of _m3_08, drawn in space in units of 1 cm with
phi = 55, theta = 30 and psi = 70 degrees. (a) The tip O at the origin of the room axes; the line of nodes n in the
floor at the angle phi from x; the axis e3 at the angle theta from z; and on the disc a mark e1 at the angle psi from
the direction of n. (b) The three rates as vectors from O, phi-dot along z, theta-dot along n and psi-dot along e3,
and their sum omega (eq:gyr-omega-sum); the lengths are for the drawing only."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style

PHI, TH, PSI = math.radians(60), math.radians(30), math.radians(70)
RM = k.euler_matrix(PHI, TH, PSI)
N, E1, E3 = k.nodes(PHI), RM[:, 0], RM[:, 2]
assert abs(N @ E3) < 1e-12 and np.allclose(math.cos(PSI) * N + math.sin(PSI) * np.cross(E3, N), E1)
ALT = ("(a) Grey axes x, y and z from a point O. A dashed line n lies in the floor, at the angle phi from x. A black "
       "axis e 3 leans from z by the angle theta, and a circle, the rim of a disc, sits on it at right angles. From "
       "the centre of the circle a dashed line runs parallel to n, and a red radius runs to a mark e 1, at the angle "
       "psi from the dashed line. (b) Three arrows laid head to tail from O: phi dot straight up, then theta dot along "
       "n, then psi dot along e 3. A red arrow, omega, runs from O to the head of the last one.")


@figure("m3-08-angles", size=(FULL, 2.7), panels=2, share=False, ratios=(1.2, 1.0), view=(-60, 25),
        alt=ALT)
def angles(a, b):
    for i, (name, pos) in enumerate((("x", "below"), ("y", "right"), ("z", "above"))):
        e = np.eye(3)[i] * (5.8 if i == 2 else 4.2)
        a.segment3((0, 0, 0), e, color="muted", width=style.CTRL, arrow=True)
        a.label(e, name, pos=pos, color="muted", gap=2)
    a.segment3(-2.5 * N, 4.6 * N, color="ink", width=style.CTRL, dash="dashed")
    a.label(4.6 * N, "n", pos="right", gap=2)
    a.segment3((0, 0, 0), 5.6 * E3, color="ink", width=style.CURVE, arrow=True)
    a.label(5.6 * E3, r"\mathbf{e}_3", pos="above", gap=2)
    cen = 3.8 * E3
    a.path(a.P(k.circle3(cen, E3, 1.7)), color="ink", width=style.CTRL)
    a.path(a.P([cen, cen + 1.7 * N]), color="ink", width=style.CTRL, dash="dashed")
    a.path(a.P([cen, cen + 1.7 * E1]), color="accent", width=style.VECTOR)
    a.point(cen + 1.7 * E1, r=1.6, color="accent")
    a.label(cen + 1.7 * E1, r"\mathbf{e}_1", pos="above", color="accent", gap=2)
    m = k.arc3(a, cen, N, E1, 1.0)
    a.label(m, r"\psi", pos="right", gap=1.5)
    m = k.arc3(a, (0, 0, 0), (1, 0, 0), N, 2.6)
    a.label(m, r"\phi", pos="right", gap=1.5)
    m = k.arc3(a, (0, 0, 0), (0, 0, 1), E3, 2.0)
    a.label(m, r"\theta", pos="above", gap=1.5)
    a.point((0, 0, 0), r=1.4)
    a.label((0, 0, 0), "O", pos="above left", gap=3)
    a.caption = "the three angles"

    parts = ((1.6 * np.array([0, 0, 1.0]), r"\dot\phi", "left"), (1.3 * N, r"\dot\theta", "above"),
             (2.4 * E3, r"\dot\psi", "right"))
    p = np.zeros(3)
    for v, name, pos in parts:
        b.segment3(p, p + v, color="ink", width=style.VECTOR, arrow=True)
        b.label(p + v / 2, name, pos=pos, gap=2)
        p = p + v
    b.segment3((0, 0, 0), p, color="accent", width=style.CURVE, arrow=True)
    b.label(0.3 * p, r"\boldsymbol\omega", pos="right", color="accent", gap=3)
    b.point((0, 0, 0), r=1.4)
    b.label((0, 0, 0), "O", pos="below", gap=3)
    b.caption = "the three rates add"
