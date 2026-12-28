"""Q2, Chapter 6, fig:cmt-cut-ladder. The ladder operators cut after four levels, and their commutator.
"""

import math
import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import comm  # noqa: E402

DOWN = [[math.sqrt(k) if k == j + 1 else 0 for k in range(4)] for j in range(4)]
UP = [list(r) for r in zip(*DOWN)]
REST = comm(DOWN, UP)
assert all(abs(REST[j][k] - ((1 if j < 3 else -3) if j == k else 0)) < 1e-12 for j in range(4) for k in range(4))
ALT = ("Two square tables with four rows. In table a the numbers root 1, root 2 and root 3 stand next to the diagonal, one "
       "place to the right. All other fields are empty. In table b the diagonal has 1, 1, 1 and, in red, minus 3.")


def table(c, cells, head):
    for j in range(4):
        for k in range(4):
            t = cells(j, k)
            x, y = k, 3 - j
            c.region([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], color="accent" if "-" in t else "muted",
                     k=0.7 if "-" in t else 0.82 if t else 0.97, edge="ink")
            if t:
                c.label((x + 0.5, y + 0.5), t, pos="center", size="footnotesize")
        c.label((0, 3.5 - j), str(j), pos="left", size="footnotesize", gap=5)
        c.label((j + 0.5, 4), str(j), pos="above", size="footnotesize", gap=4)
    c.label((-0.75, 2), head, pos="left")
    c.view(-2.6, 4.6, -0.1, 4.6)


@figure("q2-06-cut-ladder", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def cut(a, b):
    table(a, lambda j, k: rf"\sqrt{k}" if k == j + 1 else "", r"\hat{a}")
    table(b, lambda j, k: ("1" if j < 3 else "-3") if j == k else "", r"[\hat{a}, \hat{a}^\dagger]")
    a.caption, b.caption = "the way down", "the commutator"
