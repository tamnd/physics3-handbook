"""Q2, Chapter 6, fig:cmt-labels. Four wells at the corners of a square: energy and two mirrors.
"""

import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import act, comm  # noqa: E402

# the wells in the order: upper left, upper right, lower left, lower right
H = [[0, -1, -1, 0], [-1, 0, 0, -1], [-1, 0, 0, -1], [0, -1, -1, 0]]
M1 = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]
M2 = [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]
CELL = {(p, q): (1, p, q, p * q) for p in (1, -1) for q in (1, -1)}
E = {k: -k[0] - k[1] for k in CELL}
assert all(comm(a, b) == [[0] * 4] * 4 for a, b in ((H, M1), (H, M2), (M1, M2)))
assert all(act(M1, s) == [k[0] * x for x in s] and act(M2, s) == [k[1] * x for x in s] for k, s in CELL.items())
assert all(act(H, s) == [E[k] * x for x in s] for k, s in CELL.items())
ALT = ("A table with two columns and two rows. Each field shows four wells at the corners of a square. Upper left: four "
       "plus signs, energy minus 2. Upper right: plus at the left and minus at the right, energy 0. Lower left: plus above "
       "and minus below, energy 0. Lower right: plus and minus change from corner to corner, energy plus 2.")


@figure("q2-06-labels", size=(WIDE, 2.7), alt=ALT)
def labels(c):
    for (p, q), s in CELL.items():
        x, y = 0 if p == 1 else 4.2, 0 if q == 1 else -2.3
        for v, (u, w) in zip(s, ((0, 1), (1, 1), (0, 0), (1, 0))):
            a, b = x + u * 0.95, y + w * 0.95
            for d in ((0.95, 0), (0, 0.95)):
                if a + d[0] < x + 1 and b + d[1] < y + 1:
                    c.segment((a + 0.316 * d[0], b + 0.316 * d[1]), (a + 0.684 * d[0], b + 0.684 * d[1]), color="ink", width=style.AXIS)
            c.region([(a - 0.3, b - 0.3), (a + 0.3, b - 0.3), (a + 0.3, b + 0.3), (a - 0.3, b + 0.3)],
                     color="accent" if v > 0 else "muted", k=0.7, edge="ink")
            c.label((a, b), "+" if v > 0 else "-", pos="center")
        e = E[p, q]
        c.label((x + 1.45, y + 0.48), f"E = {'+' if e > 0 else ''}{e}", pos="right", size="footnotesize")
    for x, t in ((0.475, "+1"), (4.675, "-1")):
        c.label((x, 1.65), f"M_1 = {t}", pos="center", size="footnotesize")
    for y, t in ((0.475, "+1"), (-1.825, "-1")):
        c.label((-0.75, y), f"M_2 = {t}", pos="left", size="footnotesize")
    c.view(-2.2, 6.9, -2.75, 1.95)
