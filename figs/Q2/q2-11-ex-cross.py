"""Q2, Chapter 11, fig:ptb-ex-cross. Two levels of a molecule that avoid each other in a magnetic field.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

def top(b):
    return math.hypot(10 * (b - 0.30), 0.4)


assert near(top(0.30), 0.4, 1e-12) and near(top(0.10) - 2.0, 0.0396, 1e-4)
ALT = ("Two curves against the magnetic field from 0 to 0.6 tesla, in gigahertz. The upper one comes down from 3.0 to 0.4 at 0.3 tesla and "
       "goes up again. The lower one is its mirror image below zero, with its highest point at minus 0.4. Two dashed straight lines cross at 0.3 tesla at zero.")


@figure("q2-11-ex-cross", size=(0.85 * FULL, 2.9), alt=ALT)
def cross(c):
    g = ph.Frame(c, (0, 0.6), (-3.2, 3.2), box=(0, 0, 7.4, 4.8))
    marks = [i * 0.4 for i in range(-8, 9)]
    g.axes("B", "E/h", "T", "GHz", xticks=[i / 10 for i in range(7)], yticks=marks, yticklabels=["0" if i == 8 else f"{m:.1f}" if i % 2 == 0 else "" for i, m in enumerate(marks)],
           over=(0.25, 0.25))
    for s in (1, -1):
        c.segment(g(0, 3 * s), g(0.6, -3 * s), color="muted", width=style.CTRL, dash="dashed")
        c.curve(g.fn(lambda b: s * top(b)), color="accent" if s > 0 else "ink")  # noqa: B023
