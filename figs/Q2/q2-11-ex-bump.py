"""Q2, Chapter 11, fig:ptb-ex-bump. The shifts of the first seven levels of a box by a narrow bump at x = 0.20 or 0.80.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import levels, near  # noqa: E402

SHIFT = [10 * math.sin(0.2 * n * math.pi) ** 2 for n in range(1, 8)]
WIDE = levels([(0.175, 0.0), (0.05, 0.1), (0.775, 0.0)], 2)  # a bump of 0.10 eV and 0.05 nm
assert near(SHIFT[0], 3.45, 0.01) and near(SHIFT[1], 9.05, 0.01) and near(SHIFT[4], 0, 1e-9) and len(WIDE) == 2
ALT = ("Seven dots on upright lines for the levels n from 1 to 7, with the shift in milli-electronvolts: 3.5, 9.0, 9.0, 3.5, 0, 3.5 and 9.0.")


@figure("q2-11-ex-bump", size=(0.85 * FULL, 2.3), alt=ALT)
def bump(c):
    g = ph.Frame(c, (0, 7.5), (0, 10), box=(0, 0, 7.4, 3.6))
    g.axes("n", r"\Delta E_n", "", "meV", xticks=range(1, 8), yticks=(0, 2, 4, 6, 8, 10), over=(0.2, 0.25))
    for n, y in enumerate(SHIFT, 1):
        c.segment(g(n, 0), g(n, y), color="ink", width=style.AXIS)
        c.point(g(n, y), color="accent", r=2.6)
