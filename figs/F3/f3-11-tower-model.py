"""F3, Chapter 11, fig:eig-tower-model. The tower of three floors as a model.

(a) Three floors (blocks labelled m) on two columns, each storey of sideways stiffness k, drawn in a small lean: the
floors shifted by 0.15, 0.27 and 0.34 (units of the drawing, the shape of mode 1 times 0.34, asserted to rise up the
tower), with dashed rest lines and the shifts x1, x2 and x3. (b) The same model on its side: a wall (the base), three
springs k and three masses m, free at the right. (c) The stiffness matrix K/k = [[2, -1, 0], [-1, 2, -1], [0, -1, 1]]
of @eq:eig-tower as a grid of numbers; the four entries to which the spring between floors 1 and 2 adds are shaded
(accent). The matrix is asserted to be the sum of the three spring matrices.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

KM = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 1]])
SPRINGS = [(None, 0), (0, 1), (1, 2)]          # the base to floor 1, floor 1 to 2, floor 2 to 3
total = np.zeros((3, 3), int)
for i, j in SPRINGS:
    s = np.zeros((3, 3), int)
    if i is None:
        s[j, j] = 1
    else:
        s[i, i] = s[j, j] = 1
        s[i, j] = s[j, i] = -1
    total += s
assert np.array_equal(total, KM)
LEAN = 0.34 * np.array([0.445, 0.802, 1.0])
assert np.all(np.diff(LEAN) > 0) and round(LEAN[0], 2) == 0.15 and round(LEAN[1], 2) == 0.27

ALT = ("Three panels. (a) A tower of three floors, each a block labelled m, on two columns, leaning a little to "
       "the right; each storey is labelled k, and arrows from the dashed rest lines give the shifts x1, x2 and x3 of "
       "the floors. (b) The same tower on its side: a wall, then a spring k, a mass m, a spring k, a mass m, a spring "
       "k and a last mass m with nothing beyond it. (c) A grid of three by three numbers: 2, minus 1, 0; minus 1, 2, "
       "minus 1; 0, minus 1, 1. The four entries in the top left corner are shaded.")


@figure("f3-11-tower-model", size=(FULL, 2.6), panels=3, ratios=(0.8, 1.35, 0.85), share=False, alt=ALT)
def tower_model(a, b, c):
    H, W = 1.0, 1.1
    ph.ground(a, -1.0, 1.0, 0.0)
    xs = [0.0] + list(LEAN)
    for s in (-0.4, 0.4):
        a.path([(s + xs[j], j * H) for j in range(4)], color="ink", width=style.VECTOR)
    for j in range(1, 4):
        a.path([(0, j * H - 0.12), (0, j * H + 0.42)], color="muted", width=style.CONSTR, dash="dashed")
        ph.block(a, (xs[j], j * H + 0.12), w=W, h=0.24, label=None)
        a.label((xs[j] + W / 2, j * H + 0.12), "m", pos="right", gap=3)
        a.arrow((0, j * H + 0.36), (xs[j], j * H + 0.36), color="accent", width=style.VECTOR)
        a.label((xs[j], j * H + 0.36), f"x_{j}", pos="right", gap=2, color="accent")
        a.label((-0.4 + xs[j - 1] / 2 + xs[j] / 2, (j - 0.5) * H), "k", pos="left", gap=3)
    a.caption = "the tower"

    ph.wall(b, 0.0, -0.45, 0.45)
    x = 0.0
    for j in range(3):
        ph.spring(b, (x, 0), (x + 0.95, 0), coils=4, width=0.22, label="k")
        ph.block(b, (x + 1.25, 0), w=0.6, h=0.6, label="m")
        x += 1.55
    b.caption = "on its side"

    for i in range(3):
        for j in range(3):
            p = (j * 0.7, -i * 0.6)
            if i < 2 and j < 2:
                c.polygon([(p[0] - 0.33, p[1] - 0.28), (p[0] + 0.33, p[1] - 0.28), (p[0] + 0.33, p[1] + 0.28),
                           (p[0] - 0.33, p[1] + 0.28)], fill=tint("accent", 0.8), color=None)
            c.label(p, str(KM[i, j]), pos="center")
    c.path([(-0.4, 0.35), (-0.5, 0.35), (-0.5, -1.55), (-0.4, -1.55)], color="ink", width=style.VECTOR)
    c.path([(1.8, 0.35), (1.9, 0.35), (1.9, -1.55), (1.8, -1.55)], color="ink", width=style.VECTOR)
    c.label((-0.5, -0.6), r"\mathsf{K} = k", pos="left", gap=3)
    c.caption = "the matrix"
