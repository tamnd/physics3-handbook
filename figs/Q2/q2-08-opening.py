"""Q2, Chapter 8, fig:hyd-opening. 2600 simulated finds of the electron in the state 1s, seen from one side, with Bohr's circle.
"""

import math
import os
import random
import sys

from phb.figlib import FULL, figure

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near, throw  # noqa: E402

N = 2600
RNG = random.Random(1926)
DOTS = []
for r in throw(1, 0, N, 1913, far=12.0):
    z, f = 2 * RNG.random() - 1, 2 * math.pi * RNG.random()
    DOTS.append((r * math.sqrt(1 - z * z) * math.cos(f), r * z))
SEEN = sum(math.hypot(*p) < 1 for p in DOTS) / N
assert 0.46 < SEEN < 0.52, SEEN
assert near(sum(math.hypot(*p) < 9 for p in DOTS) / N, 1, 2)
ALT = ("A round cloud of dots on a white ground. It is dense in the middle and gets thinner towards the outside, without an edge. A red "
       "circle lies around the middle, and about half of all dots are inside it. A few single dots lie more than four times as far out.")


@figure("q2-08-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    c.view(-6.4, 6.4, -3.45, 3.45)
    for x, y in DOTS:
        if abs(x) < 6.3 and abs(y) < 3.4:
            c.point((x, y), color="ink", r=0.55)
    c.circle((0, 0), 1, color="accent", width=1.4)
    c.arrow((3.4, 2.6), (0.76, 0.76), color="accent", width=0.6)
    c.label((3.4, 2.6), r"53\,\mathrm{pm}", pos="right", color="accent")
