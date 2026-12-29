"""Q2, Chapter 9, fig:spn-two-periods. The counts of 1975 with a curve that returns after one turn and one that returns after two.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import COUNTS, near  # noqa: E402

ONCE = 3.49  # mT in the gap for one turn, calculated in the paper


def fit(length):
    """Mean and swing by least squares for the damping length, with the lowest value at zero field."""
    f = [(-math.exp(-abs(x) / length) * math.cos(math.pi * x / ONCE), y) for x, y in COUNTS]
    n, s, t = len(f), sum(u for u, _ in f), sum(v for _, v in f)
    amp = (n * sum(u * v for u, v in f) - s * t) / (n * sum(u * u for u, _ in f) - s * s)
    mid = (t - amp * s) / n
    return sum((mid + amp * u - v) ** 2 for u, v in f), mid, amp, length


REST, MID, AMP, LONG = min(fit(k / 10) for k in range(20, 1000))
ALT = ("Two pictures with the same thirty dots against the angle of the turn, from minus 120 to 1800 degrees. The dots are low at 0, "
       "high at 360, low at 720, high near 1000, low near 1150 and high near 1650. Picture a: a dashed curve that repeats every 360 "
       "degrees is low at 360, where the dots are high. Picture b: a curve that repeats every 720 degrees goes with the dots, "
       "and drifts away from them a little to the right.")


@figure("q2-09-two-periods", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def two_periods(a, b):
    for c, turns, name in ((a, 1, "back after one turn"), (b, 2, "back after two turns")):
        g = ph.Frame(c, (-150, 1820), (2200, 3300), box=(0, 0, 4.6, 2.9))
        g.axes(r"\alpha", "N_1 - N_2", "deg", "", xticks=[0, 360, 720, 1080, 1440, 1800], yticks=[2200, 2600, 3000], over=(0.12, 0.1))
        g.curve(lambda k, t=turns: MID - AMP * math.exp(-abs(k) / 360 * ONCE / LONG) * math.cos(math.radians(k) / t), n=260, color="ink",
                dash="dashed" if turns == 1 else "solid")
        for x, y in COUNTS:
            g.point(360 * x / ONCE, y, color="accent")
        c.caption = name
