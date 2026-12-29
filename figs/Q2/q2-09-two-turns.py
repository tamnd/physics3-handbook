"""Q2, Chapter 9, fig:spn-two-turns. The direction of a spin and the two hands of its state, for two turns around z.
"""

import cmath
import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import clock, ket, mean, near  # noqa: E402

R2 = math.sqrt(0.5)
STEPS = (0, 180, 360, 540, 720)


def state(alpha):
    h = 0.5j * math.radians(alpha)
    return R2 * cmath.exp(-h), R2 * cmath.exp(h)


for k in STEPS:
    m = mean(state(k))
    assert near(m[0], math.cos(math.radians(k)), 9) and near(m[2], 0, 9)
assert near(state(360)[0].real, -R2, 9) and near(state(720)[1].real, R2, 9)
ALT = ("Three rows of five clocks each, for turns by 0, 180, 360, 540 and 720 degrees. Upper row, the direction of the spin: right, left, "
       "right, left, right. Middle row, the amplitude of plus z: right, down, left, up, right. Lower row, the amplitude of "
       "minus z: right, up, left, down, right.")


@figure("q2-09-two-turns", size=(FULL, 2.9), alt=ALT)
def two_turns(c):
    for i, k in enumerate(STEPS):
        x = 1.75 * i
        up, down = state(k)
        clock(c, (x, 0), 0.8 * cmath.exp(1j * math.radians(k)), 0.62, color="ink")
        clock(c, (x, -1.6), up, 0.62)
        clock(c, (x, -3.0), down, 0.62)
        c.label((x, 0.65), rf"{k}^\circ", pos="above", size="footnotesize", gap=3)
    c.text((-0.9, 0), "direction", pos="left", size="footnotesize", gap=2)
    c.label((-0.9, -1.6), ket("+z"), pos="left", size="footnotesize", gap=2)
    c.label((-0.9, -3.0), ket("-z"), pos="left", size="footnotesize", gap=2)
    c.view(-2.6, 7.8, -3.75, 1.15)
