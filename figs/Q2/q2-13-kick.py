"""Q2, Chapter 13, fig:tdp-kick. A sudden push and a slow one, and the probability of a step against the length of the push.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import near  # noqa: E402

FAST, SLOW = 0.1, 0.6  # the lengths of the two pushes in periods of the spring


def rest(u):
    """The probability for a push with the length u in periods, compared with a sudden push of the same total."""
    return math.exp(-(2 * math.pi * u) ** 2 / 2)


assert near(rest(0.1), 0.82, 2) and near(rest(1.0) * 1e9, 2.7, 1) and rest(SLOW) < 1e-3
ALT = ("Picture a: two forces against the time from minus 1.5 to 1.5 periods of the spring. The black one is a tall narrow peak. The red one is a low wide hill "
       "with the same area. Picture b: the probability of the step against the length of the push from 0 to 1 period. It falls from 1, is 0.82 "
       "at 0.1 with a black dot, one half at 0.19, and nearly 0 from 0.5 on. A red dot lies on the axis at 0.6.")


@figure("q2-13-kick", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def kick(a, b):
    f = ph.Frame(a, (-1.5, 1.5), (0, 6.3), box=(0, 0, 4.4, 3.2))
    f.axes("t/T_0", "F", "", "", xticks=(-1, 0, 1), yticks=(), over=(0.2, 0.15))
    for u, col in ((FAST, "ink"), (SLOW, "accent")):
        f.curve(lambda t, u=u: math.exp(-(t / u) ** 2) / (u * math.sqrt(math.pi)), color=col, n=300)
    g = ph.Frame(b, (0, 1), (0, 1.1), box=(0, 0, 4.4, 3.2))
    g.axes(r"\tau/T_0", "P_1", "", "", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 0.5, 1), over=(0.2, 0.15))
    g.curve(rest, color="ink", n=160)
    for u, col in ((FAST, "ink"), (SLOW, "accent")):
        g.point(u, rest(u), color=col, r=2.6)
    a.caption, b.caption = "two pushes", "the step to the next state"
