"""Q2, Chapter 11, fig:ptb-ex-terms. The size of the terms of the series for the stiff spring, for b = 0.05 and b = 0.03.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near, term  # noqa: E402

CASES = [(0.05, "accent"), (0.03, "ink")]
BEST = [min(range(1, 21), key=lambda k: term(k, b)) for b, _ in CASES]
assert BEST[0] in (6, 7) and BEST[1] in (10, 11) and near(term(BEST[0], 0.05), 1.0e-3, 1e-4) and near(term(BEST[1], 0.03), 1.4e-5, 1e-6), BEST
ALT = ("Two rows of dots against the order from 1 to 16, on a logarithmic scale from 0.000001 to 1. The red dots fall from 0.04 to a lowest "
       "value of 0.001 at the orders 6 and 7 and rise again. The black dots fall from 0.02 to 0.000014 at the orders 10 and 11 and then "
       "rise slowly.")


@figure("q2-11-ex-terms", size=(0.85 * FULL, 2.8), alt=ALT)
def terms(c):
    g = ph.Frame(c, (0, 16.5), (-6, 0), box=(0, 0, 7.4, 4.6))
    g.axes("k", "", "", "", xticks=range(0, 17, 2), yticks=range(-6, 1), yticklabels=[f"10^{{{m}}}" if m else "1" for m in range(-6, 1)], over=(0.25, 0.2))
    c.text(g(0, 0), "size of the term", pos="above right", gap=5)
    for b, color in CASES:
        row = [g(k, math.log10(term(k, b))) for k in range(1, 17) if term(k, b) < 1]
        c.path(row, color=color, width=style.CTRL)
        for q in row:
            c.point(q, color=color, r=2.0)
