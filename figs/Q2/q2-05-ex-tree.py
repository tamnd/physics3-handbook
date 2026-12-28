"""Q2, Chapter 5, exr:brk-tree-count. Counts behind two crystals in a row. SIMULATED numbers.
"""

import os
import sys

from phb.figlib import WIDE, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

N = {(1,): 647, (-1,): 353, (1, 1): 481, (1, -1): 166, (-1, 1): 86, (-1, -1): 267}
assert N[1, 1] + N[1, -1] == 647 and N[-1, 1] + N[-1, -1] == 353 and near(481 / 647, 0.743, 3)
Y = {(): 0.0, (1,): 1.0, (-1,): -1.0, (1, 1): 1.5, (1, -1): 0.5, (-1, 1): -0.5, (-1, -1): -1.5}
X = (0.0, 1.9, 4.6, 6.6)
ALT = ("A beam of 1000 photons meets a crystal marked 0 degrees. 647 go up and 353 go down. In each branch stands a "
       "crystal with an unknown angle phi. In the upper branch 481 go up and 166 down, in the lower one 86 up and 267 down.")


@figure("q2-05-ex-tree", size=(WIDE, 2.4), alt=ALT)
def ex_tree(c):
    c.arrow((0, 0), (X[1] - 0.3, 0), color="accent", width=style.VECTOR)
    c.label((0.7, 0), "1000", pos="above", size="footnotesize", gap=4)
    for key, n in N.items():
        k = len(key)
        p, q = (X[k] + 0.26, Y[key[:-1]]), (X[k + 1] - (0.3 if k < 2 else 0), Y[key])
        c.arrow(p, q, color="accent", width=style.VECTOR)
        if k < 2:
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(n), pos="above left" if key[-1] == 1 else "below left",
                    size="footnotesize", gap=3)
        else:
            c.label(q, str(n), pos="right", size="footnotesize", gap=4)
    for key, name in (((), r"0^\circ"), ((1,), r"\varphi"), ((-1,), r"\varphi")):
        x, y, r = X[len(key) + 1], Y[key], 0.26
        c.region([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color="muted", k=0.82, edge="ink")
        c.label((x, y), name, pos="center", size="footnotesize")
    c.view(-0.1, 7.4, -1.8, 1.8)
