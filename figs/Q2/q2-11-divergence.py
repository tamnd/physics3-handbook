"""Q2, Chapter 11, fig:ptb-divergence. The size of the terms of the series for the stiff spring, for four values of b.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import TERMS, near, term  # noqa: E402

LAST = 40
BEST = {b: min(range(1, LAST + 1), key=lambda k: term(k, b)) for b in (0.1, 0.05, 0.02, 0.01)}
assert BEST[0.1] <= 3 and 28 <= BEST[0.01] <= 34 and len(TERMS) == LAST + 1 and near(term(1, 0.1), 0.075, 1e-12), BEST
ALT = ("Four rows of dots against the order from 0 to 40, on a logarithmic scale from ten to the minus 16 to 100. The red row for b equal to 0.1 "
       "falls for three orders and leaves the picture at the top near the order 8. The row for 0.05 has its lowest dot near the "
       "order 6 at about 0.001. The row for 0.02 has it near 16 at about ten to the minus 7, and the row for 0.01 near 33 at about ten to the minus 14.")


@figure("q2-11-divergence", size=(FULL, 3.1), alt=ALT)
def divergence(c):
    g = ph.Frame(c, (0, 40), (-16, 2), box=(0, 0, 9, 4.8))
    marks = range(-16, 3, 4)
    g.axes("k", "", "", "", xticks=range(0, 41, 10), yticks=marks, yticklabels=[f"10^{{{m}}}" if m else "1" for m in marks], over=(0.3, 0.2))
    c.text(g(0, 2), "size of the term", pos="above right", gap=5)
    for b in BEST:
        row = [g(i, math.log10(term(i, b))) for i in range(LAST + 1) if term(i, b) < 100]
        color = "accent" if b == 0.1 else "ink"
        c.path(row, color=color, width=style.AXIS)
        for q in row:
            c.point(q, color=color, r=1.5)
        i, side = {0.1: (12, "right"), 0.05: (22, "right"), 0.02: (30, "above left"), 0.01: (30, "above")}[b]
        c.label(g(i, math.log10(term(i, b))), f"b = {b}", pos=side, color=color, gap=6)
