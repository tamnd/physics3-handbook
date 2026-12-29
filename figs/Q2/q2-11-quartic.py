"""Q2, Chapter 11, fig:ptb-quartic. The two lowest levels of a spring with a term of the fourth power, exact and in two orders.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near, spring  # noqa: E402

BS = [0.2 * i / 40 for i in range(41)]
assert near(spring(0.2, 0), 0.6024, 1e-4) and near(spring(0.2, 1), 1.9505, 1e-4)
CASES = ((0.5, 0.75, -21 / 8, (0.5, 0.66), [0.5, 0.55, 0.6, 0.65]), (1.5, 3.75, -165 / 8, (1.4, 2.3), [1.4, 1.6, 1.8, 2.0, 2.2]))
ALT = ("Two plots of a level against b from 0 to 0.2. Picture a, the lowest level: the black curve rises from 0.50 to 0.60, the dashed line rises to 0.65, "
       "the red curve reaches a top near 0.553 and falls back to 0.545. Picture b, the next level: the black curve rises from 1.5 to 1.95, the dashed line "
       "leaves the picture at 2.25, the red curve reaches a top near 1.67 at 0.09 and falls below 1.45.")


@figure("q2-11-quartic", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def quartic(a, b):
    for p, m, (e0, e1, e2, yr, marks) in ((a, 0, CASES[0]), (b, 1, CASES[1])):
        g = ph.Frame(p, (0, 0.2), yr, box=(0, 0, 4.0, 3.2))
        g.axes("b", rf"E_{m}/\hbar\omega", "", "", xticks=(0, 0.05, 0.1, 0.15, 0.2), yticks=marks, over=(0.2, 0.2))
        p.path([g(x, e0 + e1 * x) for x in (0, 0.2)], color="ink", width=style.AXIS, dash="dashed")
        p.curve([g(x, e0 + e1 * x + e2 * x * x) for x in BS])
        p.path([g(x, spring(x, m)) for x in BS], color="ink", width=style.CURVE)
        p.caption = f"$n = {m}$"
