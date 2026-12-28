"""Q2, Chapter 5, fig:brk-mean. The mean value of the crystal at 0 degrees for photons at the angle alpha. The dots are means
of 100 results. SIMULATED with a fixed seed.
"""

import math
import os
import random
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, passes  # noqa: E402

DRAW = random.Random(3)
DOTS = [(t, sum(1 if DRAW.random() < passes((1, 0), ket(t)) else -1 for _ in range(100)) / 100) for t in range(0, 181, 15)]
ALT = ("A cosine curve against the direction of the photons from 0 to 180 degrees. It starts at 1, crosses zero "
       "at 45 degrees, reaches minus 1 at 90 degrees, crosses zero at 135 degrees and comes back to 1. Dots at "
       "every 15 degrees lie close to the curve, and those at 0, 90 and 180 degrees lie on it.")


@figure("q2-05-mean", size=(WIDE, 2.2), alt=ALT)
def mean(c):
    g = ph.Frame(c, (0, 180), (-1.15, 1.15), box=(0, 0, 6.2, 3.0))
    g.axes(r"\alpha", r"\langle A\rangle", "deg", "", xticks=[0, 45, 90, 135, 180], yticks=[-1, 0, 1], over=(0.12, 0.1))
    c.segment(g(0, 0), g(180, 0), color="muted", width=style.CTRL)
    g.curve(lambda t: math.cos(math.radians(2 * t)), n=180, color="accent")
    for t, m in DOTS:
        g.point(t, m)
