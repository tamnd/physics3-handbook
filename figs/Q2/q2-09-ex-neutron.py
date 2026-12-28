"""Q2, Chapter 9, fig:spn-ex-neutron. Simulated shares of the first detector against field times length, for neutrons of 3500 m/s.
"""

import math
import random
import os
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

RATE, SPEED, MANY = 29.1647, 3500, 900  # MHz/T, m/s, neutrons for each dot
BACK = 2 * SPEED / RATE / 1e6 * 1e4  # field times length for two turns, in units of 1e-4 T m
DRAW = random.Random(93)


def share(x):
    return (1 + math.cos(2 * math.pi * x / BACK)) / 2


DOTS = [(k / 8, sum(DRAW.random() < share(k / 8) for _ in range(MANY)) / MANY) for k in range(49)]
assert near(BACK, 2.40, 2) and near(6.62607e-34 / 1.67493e-27 / SPEED * 1e9, 0.113, 3)
ALT = ("Simulated dots of a wave against the product of field and length, from 0 to 6 in units of 0.0001 tesla metre. The dots start at 1, "
       "fall to 0 at 1.2, are back at 1 at 2.4, and repeat this. They are at 0 at 3.6 and 6.0 and at 1 at 4.8.")


@figure("q2-09-ex-neutron", size=(WIDE, 2.5), alt=ALT)
def ex_neutron(c):
    g = ph.Frame(c, (0, 6), (0, 1.1), box=(0, 0, 6.2, 3.2))
    g.axes(r"B\ell\ (10^{-4}\,\mathrm{T\,m})", "P_1", "", "", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    for x, y in DOTS:
        g.point(x, y, color="accent")
