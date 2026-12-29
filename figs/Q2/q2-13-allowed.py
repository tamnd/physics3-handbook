"""Q2, Chapter 13, fig:tdp-allowed. The levels of hydrogen up to n = 4, sorted by l, and the steps that light may cause.
"""

import os
import sys

from phb.figlib import figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HEIGHT = {1: 0.0, 2: 1.7, 3: 2.75, 4: 3.5}  # not to scale
STEPS = [(n, k, m, j) for n in HEIGHT for k in range(n) for m in range(1, n) for j in (k - 1, k + 1) if 0 <= j < m]
assert len(STEPS) == 14 and not any(n == 2 and k == 0 for n, k, _, _ in STEPS)
ALT = ("Four columns of short level lines, marked s, p, d and f. The column s has the levels n = 1 to 4, p has 2 to 4, d has 3 and 4, and f has 4. "
       "The heights are not to scale. Fourteen slanted lines lead from a level down to lower levels, each to a neighbour column. The level 2s is red. No line leads down from it.")


@figure("q2-13-allowed", size=(4.6, 3.1), alt=ALT)
def allowed(c):
    def end(n, k, m, j):
        """The two ends of a line: spread along the levels, so that the lines do not meet at one point."""
        s = 1 if j > k else -1
        return (2 * k + s * 0.2 + 0.12 * (3 - m), HEIGHT[n]), (2 * j - s * 0.2 + 0.12 * (n - 3), HEIGHT[m])
    for step in STEPS:
        p, q = end(*step)
        c.segment(p, q, color="muted", width=style.VECTOR)
    for n, y in HEIGHT.items():
        for k in range(n):
            c.segment((2 * k - 0.62, y), (2 * k + 0.62, y), color="accent" if (n, k) == (2, 0) else "ink", width=style.CURVE)
        c.label((-0.62, y), f"n = {n}", pos="left", gap=6)
    for k, name in enumerate("spdf"):
        c.text((2 * k, HEIGHT[4]), name, pos="above", gap=8)
    c.view(-1.6, 6.8, -0.2, 4.0)
