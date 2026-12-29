"""Q3, Chapter 1, fig:sym-table. A unitary table of three rows and columns as hands, and why two of its columns are at right angles.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import WAVES, clock, near  # noqa: E402

COLS = [WAVES[0], WAVES[1], WAVES[-1]]
PROD = [a.conjugate() * b for a, b in zip(COLS[1], COLS[2], strict=True)]
assert abs(sum(PROD)) < 1e-12 and all(near(abs(z), 1 / 3, 9) for z in PROD) and near(abs(COLS[1][2]), 0.577, 3)
ALT = ("Picture a: nine circles in three rows and three columns between two tall brackets. Each circle has a hand of the same length. In the first "
       "column all hands point to the right. In the second column they turn by 120 degrees to the left from row to row, in the third by 120 "
       "degrees to the right. Picture b: three hands in circles, one to the right, one up to the left, one down to the left. Beside "
       "them the same three arrows are put tip to tail and close a triangle with equal sides.")


@figure("q3-01-table", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def table(a, b):
    for k, col in enumerate(COLS):
        for j, z in enumerate(col):
            clock(a, (1.4 * k, -1.4 * j), z, 0.577)
    for x, s in ((-0.9, 1), (3.7, -1)):
        a.path([(x + 0.18 * s, 0.75), (x, 0.75), (x, -3.55), (x + 0.18 * s, -3.55)], color="ink", width=style.CTRL)
    a.view(-1.1, 3.9, -3.7, 0.9)
    for j, z in enumerate(PROD):
        clock(b, (0, -1.4 * j), z, 0.5, scale=3)
    p = 2.2 - 2.2j
    for z in PROD:
        q = p + 6.6 * z
        b.arrow((p.real, p.imag), (q.real, q.imag), color="accent", width=style.CURVE)
        p = q
    b.view(-0.7, 4.8, -3.7, 0.9)
    a.caption, b.caption = "the table", "columns 2 and 3"
