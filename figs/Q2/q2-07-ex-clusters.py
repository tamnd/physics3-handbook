"""Q2, Chapter 7, exr:agm-sodium-clusters. The energy of the last electron in a round well against the number of electrons.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import LEVELS  # noqa: E402

FULL_AT, STEPS = [], []
for e, l, name in LEVELS:
    start = FULL_AT[-1] if FULL_AT else 0
    FULL_AT.append(start + 2 * (2 * l + 1))
    STEPS.append((start + 1, FULL_AT[-1], e))
assert FULL_AT[:10] == [2, 8, 18, 20, 34, 40, 58, 68, 90, 92]
ALT = ("A staircase: the energy of the last electron in units of the lowest level, from 0 to 12, against the number N from 0 to 100. The steps "
       "end at 2, 8, 18, 20, 34, 40, 58, 68, 90 and 92 electrons. Their heights are 1, 2.05, 3.37, 4, 4.95, 6.05, 6.78, 8.38, 8.87, 9 and "
       "11.0.")


@figure("q2-07-ex-clusters", size=(FULL, 2.8), alt=ALT)
def clusters(c):
    g = ph.Frame(c, (0, 100), (0, 12), box=(0, 0, 9.0, 4.0))
    g.axes("N", r"E/E_\mathrm{1s}", "", "", xticks=range(0, 101, 10), yticks=range(0, 13, 2), over=(0.25, 0.35))
    last = None
    for a, b, e in STEPS[:11]:
        b = min(b, 100)
        if last:
            c.segment(g(a - 0.5, last), g(a - 0.5, e), color="muted", width=style.CTRL)
        c.segment(g(a - 0.5, e), g(b + 0.5 if b < 100 else 100, e), color="accent", width=2.0)
        last = e
