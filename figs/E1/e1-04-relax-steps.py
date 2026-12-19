"""E1, Chapter 4, fig:pot-relax-steps. Relaxation by hand on a box of 3 x 3 free nodes (ex:pot-relax-hand).

The box has 5 x 5 nodes; the top side is held at 100 V and the other three sides at 0 V. The corners touch two
sides and are never used. The free nodes start at 0 V. Each Jacobi sweep replaces every free value by the mean of
its four neighbours from the sweep before. The panels show the start, sweeps 1 and 2, and the converged grid
(500 sweeps). The exact solution is 300/7, 1475/28, 300/7 in the top row, 75/4, 25, 75/4 in the middle row and
50/7, 275/28, 50/7 in the bottom row; the assertions test the computed grid against it, and the counts of sweeps
quoted in the example (13 to within 0.5 V, 19 to within 0.05 V).
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib.tikz import tint

G0 = np.zeros((5, 5))
G0[0, 1:4] = 100.0                         # row 0 is the top side


def jacobi(g):
    n = g.copy()
    n[1:4, 1:4] = 0.25 * (g[0:3, 1:4] + g[2:5, 1:4] + g[1:4, 0:3] + g[1:4, 2:5])
    return n


STEPS = [G0, jacobi(G0), jacobi(jacobi(G0))]
EXACT = G0.copy()
for _ in range(500):
    EXACT = jacobi(EXACT)
STEPS.append(EXACT)
TRUE = np.array([[300 / 7, 1475 / 28, 300 / 7], [75 / 4, 25, 75 / 4], [50 / 7, 275 / 28, 50 / 7]])
assert np.abs(EXACT[1:4, 1:4] - TRUE).max() < 1e-9
assert np.allclose(STEPS[1][1:4, 1:4], [[25, 25, 25], [0, 0, 0], [0, 0, 0]])
assert np.allclose(STEPS[2][1:4, 1:4], [[31.25, 37.5, 31.25], [6.25, 6.25, 6.25], [0, 0, 0]])


def first(tol):
    g = G0.copy()
    for k in range(1, 200):
        g = jacobi(g)
        if np.abs(g - EXACT).max() < tol:
            return k


assert first(0.5) == 13 and first(0.05) == 19

ALT = ("Four square grids of three by three cells inside a box whose top side is at 100 volts and whose other sides "
       "are at 0 volts. At the start every dot reads 0. After one sweep the top row reads 25, 25, 25. After two "
       "sweeps the top row reads 31.25, 37.5, 31.25 and the middle row 6.25 each. In the solution the rows read "
       "42.86, 52.68, 42.86, then 18.75, 25, 18.75, then 7.14, 9.82, 7.14. Darker cells have higher values.")

CAPS = ["the start", "after one sweep", "after two sweeps", "the solution"]


W = 1.6


def number(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


@figure("e1-04-relax-steps", size=(FULL, 3.6), panels=4, cols=2, alt=ALT)
def relax_steps(*cs):
    # each free node is drawn as a cell W wide and 1 high, wide enough for "31.25"; the walls of the box are the
    # edges of the 3 x 3 block of cells
    for c, g, cap in zip(cs, STEPS, CAPS):
        c.view(-0.2, 3 * W + 0.2, -0.55, 3.55)
        for i in range(1, 4):                       # row i of the grid is the row of cells at the height 3 - i
            for j in range(1, 4):
                v = g[i, j]
                x0, y0 = (j - 1) * W, 3 - i
                c.polygon([(x0, y0), (x0 + W, y0), (x0 + W, y0 + 1), (x0, y0 + 1)],
                          fill=tint("accent", 0.95 - 0.6 * v / 55), color="muted", width=style.CTRL)
                c.label((x0 + W / 2, y0 + 0.5), number(v), pos="center", size="footnotesize", gap=0,
                        color="white" if v > 35 else "ink")
        c.path([(0, 3), (3 * W, 3)], color="accent", width=style.CURVE * 2)
        c.path([(3 * W, 3), (3 * W, 0), (0, 0), (0, 3)], color="ink", width=style.CURVE * 2)
        c.label((1.5 * W, 3), r"100\ \mathrm{V}", pos="above", color="accent", size="footnotesize")
        c.label((1.5 * W, 0), r"0\ \mathrm{V}", pos="below", size="footnotesize")
        c.caption = cap
