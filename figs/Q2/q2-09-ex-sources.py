"""Q2, Chapter 9, fig:spn-ex-sources. The chance that both spins pass, for three sources of pairs.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import R2, STATES, near, spin  # noqa: E402

LEFT = STATES["+x"]


def both(pair, v):
    return abs(sum(complex(LEFT[i]).conjugate() * complex(v[j]).conjugate() * pair[i][j] for i in (0, 1) for j in (0, 1))) ** 2


def singlet(b):
    return both(((0, R2), (-R2, 0)), spin(b))


def triplet(b):
    return both(((0, R2), (R2, 0)), spin(b))


def coin(b):
    return (both(((0, 1), (0, 0)), spin(b)) + both(((0, 0), (1, 0)), spin(b))) / 2


for k in range(0, 181, 10):
    s = math.sin(math.radians(k))
    assert near(singlet(k), (1 - s) / 4, 9) and near(triplet(k), (1 + s) / 4, 9) and near(coin(k), 0.25, 9)
ALT = ("Three curves against the angle beta from 0 to 180 degrees. All start at 0.25 and end there. Curve 1 rises to 0.5 at 90 degrees. "
       "Curve 2 stays at 0.25. Curve 3 falls to 0 at 90 degrees.")


@figure("q2-09-ex-sources", size=(WIDE, 2.5), alt=ALT)
def ex_sources(c):
    g = ph.Frame(c, (0, 180), (0, 0.55), box=(0, 0, 6.2, 3.2))
    g.axes(r"\beta", "P_{++}", "deg", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.25, 0.5], over=(0.12, 0.1))
    for f, x, color, pos, lab in ((triplet, 40, "accent", "above left", "1"), (coin, 90, "ink", "above", "2"),
                                  (singlet, 40, "accent", "below left", "3")):
        g.curve(f, n=120, color=color, dash="dashed" if lab == "3" else "solid")
        c.label(g(x, f(x)), lab, pos=pos, size="footnotesize", gap=4)
