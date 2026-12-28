"""Q2, Chapter 7, fig:agm-full-shell. The densities of the five states with l = 2, one on top of the other.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near, theta  # noqa: E402

ORDER = (0, 1, -1, 2, -2)
FLAT = 5 / (4 * math.pi)
assert near(FLAT, 0.398, 3) and all(near(sum(theta(2, m, t) ** 2 for m in ORDER), FLAT, 9) for t in range(0, 181, 5))
TINT = {0: "accent!55", 1: "ink!28", -1: "ink!14", 2: "accent!28", -2: "accent!12"}
ALT = ("Five areas on top of each other against theta from 0 to 180 degrees. The lowest one, for m equal to 0, is high at both ends and low "
       "between, with a small hill at 90 degrees. The two areas for 1 and minus 1 have hills at 45 and 135 degrees. The two areas for "
       "2 and minus 2 are thickest at 90 degrees. The upper edge of the pile is a straight level line at 0.398.")


@figure("q2-07-full-shell", size=(FULL, 2.7), alt=ALT)
def shell(c):
    g = ph.Frame(c, (0, 180), (0, 0.42), box=(0, 0, 9.0, 4.0))
    g.axes(r"\theta", "|Y|^2", "^\\circ", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.1, 0.2, 0.3, 0.4], over=(0.25, 0.3), grid=False)
    low = [0.0] * 181
    for m in ORDER:
        high = [y + theta(2, m, t) ** 2 for t, y in enumerate(low)]
        c.path([g(t, y) for t, y in enumerate(low)] + [g(t, high[t]) for t in range(180, -1, -1)], color=None, width=0, closed=True, fill=TINT[m], layer=1)
        c.path([g(t, y) for t, y in enumerate(high)], color="ink", width=style.CTRL)
        for t in ((9, 171) if m == 0 else (45, 135) if abs(m) == 1 else (90,)):
            y = 0.17 if m == 0 else (low[t] + high[t]) / 2
            c.label(g(t, y), f"m_l = {m}" if m == 2 else str(m), pos="center", size="footnotesize")
        low = high
    c.segment(g(0, FLAT), g(180, FLAT), color="accent", width=style.CURVE)
