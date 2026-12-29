"""Q2, Chapter 9, fig:spn-many. The share that is turned upside down by a row of equal steps.
"""

import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import many  # noqa: E402

ALT = ("Dots against the number of steps from 1 to 40. The first is at 0, the second at 0.25, the third at 0.42. The sixth "
       "is at 0.66 and the eighteenth at 0.87. The last ones come close to a dashed line at 1.")


@figure("q2-09-many", size=(WIDE, 2.3), alt=ALT)
def many_figure(c):
    g = ph.Frame(c, (0, 41), (0, 1.08), box=(0, 0, 6.2, 3.0))
    g.axes("N", "P", "", "", xticks=[1, 10, 20, 30, 40], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.12, 0.1))
    c.segment(g(0, 1), g(41, 1), color="ink", width=style.CTRL, dash="dashed")
    for n in range(1, 41):
        g.point(n, many(n), color="accent")
