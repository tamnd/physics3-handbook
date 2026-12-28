"""Q2, Chapter 5, fig:brk-row. The part of the light that gets through a row of films to 90 degrees, in N equal steps:
the square of the cosine of 90/N degrees, N times.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import row  # noqa: E402

ALT = ("A graph with dots against the number of steps, from 1 to 20. The first dot is at zero. The dots then "
       "rise: 0.25 for two steps, 0.42 for three, 0.76 for nine and 0.88 for twenty. They come closer and closer "
       "to a dashed line at 1.")


@figure("q2-05-row", size=(FULL, 2.0), alt=ALT)
def rows(c):
    g = ph.Frame(c, (0, 20.5), (0, 1.05), box=(0, 0, 8.8, 2.7))
    g.axes("N", "P", "", "", xticks=[0, 1, 2, 5, 9, 15, 20], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.12, 0.1))
    c.segment(g(0, 1), g(20.5, 1), color="muted", dash="dashed", width=style.CTRL)
    for n in range(1, 21):
        p = row([90 * i / n for i in range(n + 1)])
        c.segment(g(n, 0), g(n, p), color="light", width=style.VECTOR)
        g.point(n, p, color="accent")
