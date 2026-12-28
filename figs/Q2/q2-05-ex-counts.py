"""Q2, Chapter 5, exr:brk-counts. The clicks behind a film for 1000 photons at 35 degrees and 40 false clicks at each angle.
SIMULATED with a fixed seed.
"""

import os
import random
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, passes  # noqa: E402

DRAW = random.Random(11)
COUNTS = [(t, sum(DRAW.random() < passes(ket(t), ket(35)) for _ in range(1000)) + sum(DRAW.random() < 0.04 for _ in range(1000)))
          for t in range(0, 166, 15)]
print(COUNTS, sum(n for _, n in COUNTS) / 12)
ALT = ("Dots against the angle of the film, from 0 to 165 degrees in steps of 15. They start near 710, rise to "
       "about 1040 at 30 degrees, fall to about 50 at 120 degrees and rise again to about 450 at 165 degrees.")


@figure("q2-05-ex-counts", size=(WIDE, 2.4), alt=ALT)
def ex_counts(c):
    g = ph.Frame(c, (0, 180), (0, 1150), box=(0, 0, 6.2, 3.3))
    for y in range(100, 1101, 100):
        c.segment(g(0, y), g(180, y), color="light", width=style.GRID)
    g.axes(r"\theta", "", "deg", "", xticks=range(0, 181, 30), yticks=[0, 200, 400, 600, 800, 1000], over=(0.12, 0.1))
    c.text(g(0, 1150), "clicks", pos="above", size="footnotesize", gap=6)
    for t, n in COUNTS:
        g.point(t, n, color="accent")
