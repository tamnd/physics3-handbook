"""F3, Chapter 6, fig:dvc-box. The flow through a small box, the picture behind eq:dvc-div.

(a) A box with one corner at (x, y, z) and the sides Delta x, Delta y and Delta z along the axes, in space, with the
flow v along x: an arrow enters through the face at x and a longer one leaves through the face at x + Delta x (v_x
grows along x in this sketch). (b) The box seen along z, as a square: on each of the four faces in the plane an
arrow as long as the component of v across that face, v_x(x) = 0.50 and v_x(x + Delta x) = 0.80 across the faces at
x and x + Delta x, v_y(y) = 0.35 and v_y(y + Delta y) = 0.50 across the faces at y and y + Delta y (units of the
drawing). In this sketch more leaves than enters, so the divergence is positive.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

L = np.array([1.2, 0.9, 0.7])           # the sides of the box in (a)
VX0, VX1, VY0, VY1 = 0.50, 0.80, 0.35, 0.50
assert VX1 - VX0 + VY1 - VY0 > 0

ALT = ("Two drawings of a small box in a flow. (a) A box in space with its edges along the x, y and z axes, its "
       "sides marked Delta x, Delta y and Delta z. An arrow of the flow v points into the face at x, on the left, "
       "and a longer arrow leaves through the face at x plus Delta x, on the right. (b) The same box seen along z, "
       "as a square. On each of its four sides an arrow crosses the side: v x at x enters on the left and a longer "
       "v x at x plus Delta x leaves on the right; v y at y enters at the bottom and a longer v y at y plus Delta y "
       "leaves at the top.")


def edges(c):
    a, b, h = L
    P = [np.array(p, float) for p in ((0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0),
                                       (0, 0, h), (a, 0, h), (a, b, h), (0, b, h))]
    hidden = {(0, 3), (3, 2), (3, 7)}
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)):
        k = (min(i, j), max(i, j))
        dash = "dashed" if k in hidden or (i, j) in hidden else "solid"
        c.segment3(P[i], P[j], color="ink", width=style.CTRL if dash == "dashed" else style.VECTOR, dash=dash)
    return P


@figure("f3-06-box", size=(FULL, 1.95), panels=2, share=False, view=(-55, 22), alt=ALT)
def boxfig(a, b):
    P = edges(a)
    Lx, Ly, Lz = L
    a.polygon3([P[0], P[3], P[7], P[4]], fill="ink", k=0.85, opacity=0.6, edge=None)
    a.polygon3([P[1], P[2], P[6], P[5]], fill="accent", k=0.85, opacity=0.6, edge=None)
    mid = np.array([0.0, Ly / 2, Lz / 2])
    a.segment3(mid - (VX0 * 1.4, 0, 0), mid, color="accent", width=style.CURVE, arrow=True)
    a.segment3(mid + (Lx, 0, 0), mid + (Lx + VX1 * 1.4, 0, 0), color="accent", width=style.CURVE, arrow=True)
    a.label(mid - (VX0 * 1.4, 0, 0), "\\mathbf{v}", pos="left", color="accent")
    a.label(P[0], "(x, y, z)", pos="below")
    a.label((P[0] + P[1]) / 2, "\\Delta x", pos="below")
    a.label((P[1] + P[2]) / 2, "\\Delta y", pos="below right")
    a.label((P[2] + P[6]) / 2, "\\Delta z", pos="right")
    a.caption = "a box in a flow"

    s = 1.4
    b.view(-1.3, s + 1.6, -0.9, s + 0.95)
    b.polygon([(0, 0), (s, 0), (s, s), (0, s)], color="ink", width=style.VECTOR, fill=tint("ink", 0.94))
    k = 1.2
    b.arrow((-VX0 * k, s / 2), (0, s / 2), color="accent", width=style.CURVE)
    b.arrow((s, s / 2), (s + VX1 * k, s / 2), color="accent", width=style.CURVE)
    b.arrow((s / 2, -VY0 * k), (s / 2, 0), color="accent", width=style.CURVE)
    b.arrow((s / 2, s), (s / 2, s + VY1 * k), color="accent", width=style.CURVE)
    b.label((-VX0 * k, s / 2), "v_x(x)", pos="above", gap=3)
    b.label((s + VX1 * k, s / 2), "v_x(x + \\Delta x)", pos="above", gap=3)
    b.label((s / 2, -VY0 * k / 2), "v_y(y)", pos="right", gap=4)
    b.label((s / 2, s + VY1 * k / 2), "v_y(y + \\Delta y)", pos="right", gap=4)
    b.caption = "seen along $z$"
