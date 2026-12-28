"""Q2, Chapter 9, fig:spn-ex-rows. The share behind three filters against the angle of the one in the middle.
"""

import math
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near, row  # noqa: E402

assert near(row((0, 45, 90)), 0.73, 2) and all(near(row((0, b, 180)), math.sin(math.radians(b)) ** 2 / 4, 9) for b in range(0, 181, 9))
ALT = ("Three curves against the angle beta from 0 to 180 degrees. Curve 1 starts at 0, rises to 0.25 at 90 degrees and "
       "falls back to 0. Curve 2 starts at 0.5, rises to 0.73 at 45 degrees, is back at 0.5 at 90 degrees and "
       "falls to 0. Curve 3 starts at 1 and falls all the way to 0, with 0.25 at 90 degrees.")


@figure("q2-09-ex-rows", size=(WIDE, 2.5), alt=ALT)
def ex_rows(c):
    g = ph.Frame(c, (0, 180), (0, 1.05), box=(0, 0, 6.2, 3.2))
    g.axes(r"\beta", "P", "deg", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.12, 0.1))
    for last, dash, x, pos, lab in ((180, "solid", 60, "below", "1"), (90, "dashed", 75, "above right", "2"),
                                    (0, "solid", 22, "above right", "3")):
        g.curve(lambda b, last=last: row((0, b, last)), n=120, color="accent" if last == 90 else "ink", dash=dash)
        c.label(g(x, row((0, x, last))), lab, pos=pos, size="footnotesize", gap=4)
