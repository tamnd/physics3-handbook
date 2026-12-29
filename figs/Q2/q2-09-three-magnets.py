"""Q2, Chapter 9, fig:spn-three-magnets. The list (0.8, 0.6 i) and its six probabilities.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import STATES, Q, bar, chance, clock  # noqa: E402

ALT = ("Picture a: two clocks, the first with a hand of length 0.8 to the right, the second with a hand of length 0.6 "
       "straight up. Picture b: three pairs of bars. Along z they are 0.64 and 0.36, along x 0.50 and 0.50, along y 0.98 "
       "and 0.02.")


@figure("q2-09-three-magnets", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def three(a, b):
    clock(a, (0, 0), Q[0], 1.0)
    clock(a, (2.4, 0), Q[1], 1.0)
    a.label((0, -1), "0.8", pos="below", gap=4)
    a.label((2.4, -1), "0.6\\,i", pos="below", gap=4)
    a.view(-1.2, 3.6, -1.7, 1.2)
    g = ph.Frame(b, (0, 3), (0, 1.1), box=(0, 0, 4.8, 2.9))
    g.axes("", "P", "", "", xticks=[], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    for i, axis in enumerate("zxy"):
        for s, dx, col in (("+", -0.2, "accent"), ("-", 0.2, "muted")):
            p = chance(STATES[s + axis], Q)
            x, y = g(i + 0.5 + dx, 0)
            bar(b, x, y, g(0, p)[1] - y, 0.6, col)
            b.label(g(i + 0.5 + dx, p), f"{p:.2f}", pos="above", size="footnotesize", gap=3)
        b.label(g(i + 0.5, 0), axis, pos="below", gap=4)
    a.caption, b.caption = "the list", "the three magnets"
