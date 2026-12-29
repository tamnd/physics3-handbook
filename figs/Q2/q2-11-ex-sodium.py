"""Q2, Chapter 11, fig:ptb-ex-sodium. The two yellow lines of sodium in a field of 1.5 T.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import MU, near  # noqa: E402

UNIT = MU * 1.5 / 4.135667696  # mu_B B / h in GHz


def parts(g_up, j_up):
    ms = [j_up - i for i in range(int(2 * j_up) + 1)]
    return sorted(UNIT * (g_up * m - 2 * k) for m in ms for k in (0.5, -0.5) if abs(m - k) < 1.5)


ONE, TWO = parts(2 / 3, 0.5), parts(4 / 3, 1.5)
assert near(UNIT, 21.0, 0.05) and len(ONE) == 4 and len(TWO) == 6 and near(ONE[-1], 28, 0.1) and near(TWO[-1], 35, 0.1) and near(TWO[3], 7, 0.1), (ONE, TWO)
ALT = ("Two rows of upright lines against the frequency from minus 40 to 40 gigahertz. Picture a: four lines at minus 28, minus 14, 14 and 28. Picture "
       "b: six lines at minus 35, minus 21, minus 7, 7, 21 and 35.")


@figure("q2-11-ex-sodium", size=(0.95 * FULL, 1.9), panels=2, share=True, alt=ALT)
def sodium(a, b):
    for p, row in ((a, ONE), (b, TWO)):
        g = ph.Frame(p, (-42, 42), (0, 1.2), box=(0, 0, 4.4, 1.9))
        g.axes(r"\Delta f", "", "GHz", "", xticks=range(-40, 41, 10), xticklabels=["-40", "", "-20", "", "0", "", "20", "", "40"], yticks=(), over=(0.15, 0.1), yat=0)
        for x in row:
            p.segment(g(x, 0), g(x, 1), color="accent", width=2.0)
        p.caption = ""
