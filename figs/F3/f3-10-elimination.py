"""F3, Chapter 10, fig:mtx-elimination. Elimination on the augmented matrix of eq:mtx-system.

The rows of [A | b] for the three loops. Step 1 adds 1/2 times row 1 to row 2, step 2 adds 1/2 times the new row 2 to
row 3. The new zeros are in the accent, and the pivots 4, 4 and 5 of the triangular matrix are ringed. Back
substitution gives I3 = 0.45, I2 = 1.35 and I1 = 2.925 mA, the answer of _f3_10 (asserted).
"""

import numpy as np
from _f3_10 import THREE_A, THREE_B, THREE_I

from phb.figlib import FULL, figure, style

M0 = np.column_stack([THREE_A, THREE_B])
M1 = M0.copy()
M1[1] += 0.5 * M1[0]
M2 = M1.copy()
M2[2] += 0.5 * M2[1]
assert np.allclose(M1[1], (0, 4, -2, 4.5)) and np.allclose(M2[2], (0, 0, 5, 2.25))
x3 = M2[2, 3] / M2[2, 2]
x2 = (M2[1, 3] - M2[1, 2] * x3) / M2[1, 1]
x1 = (M2[0, 3] - M2[0, 1] * x2) / M2[0, 0]
assert np.allclose((x1, x2, x3), THREE_I) and np.allclose(np.diag(M2[:, :3]), (4, 4, 5))

DX, DY, GAP = 0.85, 0.6, 1.9          # the column step, the row step, the room for an arrow
WIDTH = 3 * DX + 0.25                 # from the first column to the last, with the room of the bar

ALT = ("Three augmented matrices in a row, joined by two arrows. The first has the rows 4, minus 2, 0, bar 9; minus "
       "2, 5, minus 2, bar 0; and 0, minus 2, 6, bar 0. The first arrow is marked R2 plus one half R1, and in the "
       "second matrix the row 2 is 0, 4, minus 2, bar 4.5, with its new zero in the accent colour. The second "
       "arrow is marked R3 plus one half R2, and in the third matrix the row 3 is 0, 0, 5, bar 2.25, with its new "
       "zero in the accent colour. The third matrix is upper triangular, and its diagonal entries 4, 4 and 5 are "
       "ringed.")


def entry(v: float) -> str:
    return f"{v:g}" if v >= 0 else f"-{-v:g}"


def matrix(c, x0, M, new=(), ring=False):
    top, bot = DY + 0.35, -DY - 0.35
    for side, x in ((1, x0 - 0.45), (-1, x0 + WIDTH + 0.45)):
        c.path([(x + 0.12 * side, top), (x, top), (x, bot), (x + 0.12 * side, bot)], color="ink", width=style.VECTOR)
    xb = x0 + 2 * DX + 0.5 * DX + 0.12
    c.path([(xb, top - 0.1), (xb, bot + 0.1)], color="muted", width=style.CTRL)
    for i in range(3):
        for j in range(4):
            x = x0 + j * DX + (0.25 if j == 3 else 0)
            y = DY * (1 - i)
            c.label((x, y), entry(M[i, j]), pos="center", gap=0, color="accent" if (i, j) in new else "ink")
            if ring and i == j:
                c.circle((x, y), 0.26, color="muted", width=style.CTRL)


def step(c, x0, op):
    a, b = x0 + 0.3, x0 + GAP - 0.3
    c.arrow((a, 0), (b, 0), color="ink", width=style.VECTOR)
    c.label(((a + b) / 2, 0.05), op, pos="above", size="small")


@figure("f3-10-elimination", size=(FULL, 1.0), alt=ALT)
def elimination(c):
    x = 0.0
    matrix(c, x, M0)
    x += WIDTH + 0.45
    step(c, x, r"R_2 + \tfrac{1}{2}R_1")
    x += GAP + 0.45
    matrix(c, x, M1, new={(1, 0)})
    x += WIDTH + 0.45
    step(c, x, r"R_3 + \tfrac{1}{2}R_2")
    x += GAP + 0.45
    matrix(c, x, M2, new={(2, 1)}, ring=True)
