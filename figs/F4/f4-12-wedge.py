"""F4, Chapter 12, fig:tns-wedge. Why the stress is a tensor, drawn in the x1 x2 plane.

(a) A wedge with its right angle at O, a face along x2 of the length l n1 (normal -e1), a face along x1 of the
length l n2 (normal -e2), and the slanted face of the length l with the normal n at 35 degrees from x1. The forces on
the faces, -sigma_i1 l n1, -sigma_i2 l n2 and t l, are drawn as arrows at the middle of each face; they add up to
nothing. (b) A small square
with the shears: sigma_21 up on the right face and down on the left face, sigma_12 to the right on the top face and
to the left on the bottom face; the two pairs turn the square opposite ways.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

L, NA = 1.6, 35.0
_t = math.radians(NA)
N = np.array([math.cos(_t), math.sin(_t)])
P1, P2 = np.array([0.0, L * N[0]]), np.array([L * N[1], 0.0])
assert abs((P2 - P1) @ N) < 1e-12 and abs(np.linalg.norm(P2 - P1) - L) < 1e-12

ALT = ("(a) A right-angled wedge with its right angle at the lower left. Its upright face has the length l n 1 and "
       "an arrow minus sigma i 1 l n 1 on it; its lower face has the length l n 2 and an arrow minus sigma i 2 l n 2; "
       "its slanted face, of the length l, has the unit normal n pointing up and to the right and the force t l. "
       "(b) A small square with arrows along its faces: sigma 2 1 up the right face and down the left face, sigma 1 2 "
       "to the right along the top face and to the left along the bottom face.")


@figure("f4-12-wedge", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), alt=ALT)
def wedge(a, b):
    a.path([(0, 0), P1, P2], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    a.right_angle((0, 0), P2, P1)
    a.label((0, 0), "O", pos="below left", gap=2)
    m1, m2, m3 = P1 / 2, P2 / 2, (P1 + P2) / 2
    a.label(m1, "\\ell n_1", pos="right", gap=4)
    a.label(m2, "\\ell n_2", pos="above", gap=4)
    a.label(P1 + 0.22 * (P2 - P1), "\\ell", pos=NA, gap=3)
    a.arrow(m1, m1 + (-0.55, -0.15), color="accent", width=style.VECTOR)
    a.label(m1 + (-0.55, -0.15), "-\\sigma_{i1}\\ell n_1", pos="left", gap=2)
    a.arrow(m2, m2 + (-0.2, -0.5), color="accent", width=style.VECTOR)
    a.label(m2 + (-0.2, -0.5), "-\\sigma_{i2}\\ell n_2", pos="below", gap=2)
    a.arrow(m3, m3 + (0.75, 0.65), color="accent", width=style.VECTOR)
    a.label(m3 + (0.75, 0.65), "\\mathbf{t}\\,\\ell", pos="right", gap=2)
    a.arrow(m3, m3 + 0.45 * N, color="muted", width=style.CTRL, dash="dashed")
    a.label(m3 + 0.45 * N, "\\hat{\\mathbf{n}}", pos="above", gap=2)
    for p, q, s in (((0, 0), (1.9, 0), "x_1"), ((0, 0), (0, 1.7), "x_2")):
        a.path([p, q], color="muted", width=style.CONSTR, arrow="->")
        a.label(q, s, pos="right" if s == "x_1" else "above", gap=2)
    a.caption = "the forces on a wedge"

    s = 0.55
    b.path([(-s, -s), (s, -s), (s, s), (-s, s)], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    g, h = 0.12, 0.4
    b.arrow((s + g, -h), (s + g, h), color="accent", width=style.VECTOR)
    b.label((s + g, 0), "\\sigma_{21}", pos="right", gap=3)
    b.arrow((-s - g, h), (-s - g, -h), color="accent", width=style.VECTOR)
    b.label((-s - g, 0), "\\sigma_{21}", pos="left", gap=3)
    b.arrow((-h, s + g), (h, s + g), color="ink", width=style.VECTOR)
    b.label((0, s + g), "\\sigma_{12}", pos="above", gap=3)
    b.arrow((h, -s - g), (-h, -s - g), color="ink", width=style.VECTOR)
    b.label((0, -s - g), "\\sigma_{12}", pos="below", gap=3)
    b.caption = "shears on a square"
