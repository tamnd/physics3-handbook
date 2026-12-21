"""E1, Chapter 4, fig:pot-four-sides. Why the centre of the box of ex:pot-relax-hand is at 25 V.

The solution of ex:pot-relax-hand (top side at 100 V, the other sides at 0 V) has the rows 300/7, 1475/28, 300/7;
75/4, 25, 75/4; 50/7, 275/28, 50/7. Turned by 90, 180 and 270 degrees it is the solution with the left, the bottom
and the right side at 100 V. Laplace's equation is linear, so the four grids add up to the solution with all four
sides at 100 V, which is 100 V at every node. The assertions build the top grid by Jacobi sweeps, as
fig:pot-relax-steps does, and check that the four turned grids add to 100 at each node, and that each gives the
centre 25 V.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib.tikz import tint

G = np.zeros((5, 5))
G[0, 1:4] = 100.0                          # row 0 is the top side
for _ in range(500):
    G[1:4, 1:4] = 0.25 * (G[0:3, 1:4] + G[2:5, 1:4] + G[1:4, 0:3] + G[1:4, 2:5])
TOP = G[1:4, 1:4].copy()
TRUE = np.array([[300 / 7, 1475 / 28, 300 / 7], [75 / 4, 25, 75 / 4], [50 / 7, 275 / 28, 50 / 7]])
assert np.abs(TOP - TRUE).max() < 1e-9
# np.rot90 turns counterclockwise: the top row becomes the left column
GRIDS = [(TOP, "top"), (np.rot90(TOP, 1), "left"), (np.rot90(TOP, 2), "bottom"), (np.rot90(TOP, 3), "right")]
SUM = sum(g for g, _ in GRIDS)
assert np.allclose(SUM, 100.0) and all(abs(g[1, 1] - 25) < 1e-9 for g, _ in GRIDS)
assert np.allclose(GRIDS[1][0][:, 0], TRUE[0])     # the left column of the second grid is the old top row

ALT = ("Five square grids of three by three cells, each with a number in each cell. Four of them have one side drawn "
       "in colour, the side at 100 volts: the top, the left, the bottom and the right, in turn. Each is the same "
       "solution turned by a quarter turn: 42.86, 52.68 and 42.86 next to the hot side, 18.75, 25 and 18.75 in the "
       "middle row, and 7.14, 9.82 and 7.14 at the far side. Plus signs join the four grids, and an equals sign leads "
       "to a fifth grid with all four sides in colour and 100 in every cell. The centre of each of the four grids "
       "reads 25.")

W, H = 1.0, 0.75                           # the size of a cell


def number(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def grid(c, x0, y0, g, hot):
    """The 3 x 3 grid g with its lower left corner at (x0, y0); the sides in `hot` are at 100 V."""
    for i in range(3):
        for j in range(3):
            v = g[i, j]
            x, y = x0 + j * W, y0 + (2 - i) * H
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill=tint("accent", 0.95 - 0.6 * min(v, 55) / 55),
                      color="muted", width=style.CTRL)
            c.label((x + W / 2, y + H / 2), number(v), pos="center", size="footnotesize", gap=0,
                    color="white" if v > 35 else "ink")
    x1, y1 = x0 + 3 * W, y0 + 3 * H
    sides = {"top": [(x0, y1), (x1, y1)], "bottom": [(x0, y0), (x1, y0)], "left": [(x0, y0), (x0, y1)],
             "right": [(x1, y0), (x1, y1)]}
    for name in sorted(sides, key=lambda n: n in hot):        # the sides at 100 V on top
        c.path(sides[name], color="accent" if name in hot else "ink", width=style.CURVE * 2)
    if len(hot) == 1:                                           # the centre node, 25 V in each problem
        x, y = x0 + W, y0 + H
        c.path([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="accent", width=style.CURVE, closed=True)


@figure("e1-04-four-sides", size=(FULL, 2.5), alt=ALT)
def four_sides(c):
    gap = 0.9
    step = 3 * W + gap
    rows = (3 * H + 0.45, 0.0)                # the y of the lower left corner of the two rows
    c.view(-0.2, 3 * step - gap + 0.2, -0.2, rows[0] + 3 * H + 0.2)
    places = [(0, rows[0]), (step, rows[0]), (2 * step, rows[0]), (step, rows[1])]
    for (g, hot), (x, y) in zip(GRIDS, places, strict=True):
        grid(c, x, y, g, {hot})
    grid(c, 2 * step, rows[1], SUM, {"top", "left", "bottom", "right"})
    for x, y, sym in ((3 * W + gap / 2, rows[0], "+"), (step + 3 * W + gap / 2, rows[0], "+"),
                      (step - gap / 2, rows[1], "+"), (step + 3 * W + gap / 2, rows[1], "=")):
        c.label((x, y + 1.5 * H), sym, pos="center", gap=0)
