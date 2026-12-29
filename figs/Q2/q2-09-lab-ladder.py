"""Q2, Chapter 9, fig:spn-lab-ladder. The numbers of twists that one round of the buckle joins.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

ROWS = ((-4, -2, 0, 2, 4), (-3, -1, 1, 3))
assert all(near(b - a, 2, 9) for r in ROWS for a, b in zip(r, r[1:]))
ALT = ("Two rows of circles with numbers in them. Upper row: minus 4, minus 2, 0, 2 and 4. Lower row: minus 3, minus 1, 1 and 3. Arrows "
       "with two heads join neighbours in each row, and no arrow joins the two rows. The circle with 0 is red.")


@figure("q2-09-lab-ladder", size=(0.8 * FULL, 1.5), alt=ALT)
def lab_ladder(c):
    for y, r in zip((0, -1.5), ROWS):
        for n in r:
            c.circle((n, y), 0.42, color="accent" if n == 0 else "ink", width=style.CURVE)
            c.label((n, y), str(n), pos="center", size="footnotesize", color="accent" if n == 0 else "ink")
        for n in r[:-1]:
            c.arrow((n + 0.5, y), (n + 1.5, y), color="ink", width=style.VECTOR, both=True)
    c.view(-4.6, 4.6, -2.0, 0.5)
