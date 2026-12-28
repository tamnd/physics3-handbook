"""Q2, Chapter 5, fig:brk-sum. The rows (0.6, 0.8) and (0.8, -0.6) as a difference of two projections.
"""

import os
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import E1, E2, M, near  # noqa: E402

P1, P2 = [[[u * v for v in e] for u in e] for e in (E1, E2)]
assert all(near(P1[i][j] - P2[i][j], M[i][j], 9) for i in (0, 1) for j in (0, 1))
ALT = ("Three square tables with four fields each. The first has the numbers 0.6 and 0.8, 0.8 and minus 0.6. It equals "
       "the second with 0.8, 0.4, 0.4 and 0.2, less the third with 0.2, minus 0.4, minus 0.4 and 0.8. Positive fields "
       "are red, negative ones grey, large numbers have a strong tone.")


@figure("q2-05-sum", size=(FULL, 1.6), alt=ALT)
def table_sum(c):
    for x, t, name in ((0, M, r"\hat{A}"), (3.0, P1, r"\hat{P}_+"), (6.0, P2, r"\hat{P}_-")):
        for i in (0, 1):
            for j in (0, 1):
                v, p, q = t[i][j], x + j, 1 - i
                c.region([(p, q), (p + 1, q), (p + 1, q + 1), (p, q + 1)], color="accent" if v > 0 else "muted",
                         k=1 - 0.6 * abs(v), edge="ink")
                c.label((p + 0.5, q + 0.5), f"{v:.1f}", pos="center")
        c.label((x + 1, 2), name, pos="above", size="footnotesize", gap=4)
    c.label((2.5, 1), "=", pos="center")
    c.label((5.5, 1), "-", pos="center")
    c.view(-0.1, 8.1, -0.1, 2.5)
