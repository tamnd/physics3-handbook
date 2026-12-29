"""Q2, Chapter 9, fig:spn-ex-precession. Simulated shares of muons with the spin along +x in a field along z, against the time.
"""

import math
import random
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import chance, near, spin, STATES  # noqa: E402

RATE, TILT, START, MANY = 1.355, 40, -60, 4000  # turns in a microsecond at 10 mT, degrees, degrees, particles for each dot
DRAW = random.Random(106)


def share(t):
    return chance(STATES["+x"], spin(TILT, START - 360 * RATE * t))


DOTS = [(k / 20, sum(DRAW.random() < share(k / 20) for _ in range(MANY)) / MANY) for k in range(41)]
assert near(1 / RATE, 0.74, 2) and near(share(0), 0.66, 2) and near(share(0.1) - share(0), -0.23, 1)
assert abs(DOTS[0][1] - 0.66) < 0.004 and all(abs(y - share(x)) < 0.02 for x, y in DOTS)
assert abs(min(DOTS, key=lambda d: d[1])[1] - 0.18) < 0.006 and abs(max(DOTS, key=lambda d: d[1])[1] - 0.82) < 0.006
ALT = ("Simulated dots of a wave against the time from 0 to 2 microseconds. The first dot is at 0.66, and the dots fall at first. They go "
       "between 0.18 and 0.82. The lowest places are at about 0.25, 0.98 and 1.72 microseconds, and the highest at 0.61 and 1.35.")


@figure("q2-09-ex-precession", size=(WIDE, 2.5), alt=ALT)
def ex_precession(c):
    g = ph.Frame(c, (0, 2), (0, 1.1), box=(0, 0, 6.2, 3.2))
    g.axes(r"t\ (\mu\mathrm{s})", "P_+", "", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.25, 0.5, 0.75, 1], over=(0.12, 0.1))
    for x, y in DOTS:
        g.point(x, y, color="accent")
