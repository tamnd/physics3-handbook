"""Q2, Chapter 5, fig:brk-lab-readings. The readings of the lab against the angle and against sin^2 of twice the angle. SIMULATED.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near, third  # noqa: E402

READ = ((0, 3), (10, 13), (20, 36), (30, 67), (40, 82), (45, 83), (50, 82), (60, 61), (70, 36), (80, 11), (90, 3))
PART = [(t, (v - 2) / 326) for t, v in READ]
SQ = [4 * third(t) for t, _ in PART]
MX, MY = sum(SQ) / 11, sum(y for _, y in PART) / 11
SLOPE = sum((x - MX) * (y - MY) for x, (_, y) in zip(SQ, PART)) / sum((x - MX) ** 2 for x in SQ)
assert near(SLOPE, 0.249, 3) and near(PART[5][1], 0.248, 3)
ALT = ("Picture a: eleven dots against the angle from 0 to 90 degrees. They rise from zero to 0.25 at 45 degrees and fall "
       "back to zero, close to a smooth curve. Picture b: the same dots lie along a straight line from zero to 0.25 at "
       "the value 1.")


@figure("q2-05-lab-readings", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lab_readings(a, b):
    f = ph.Frame(a, (0, 90), (0, 0.28), box=(0, 0, 4.2, 3.0))
    f.axes(r"\theta", "", "deg", "", xticks=[0, 15, 30, 45, 60, 75, 90], yticks=[0, 0.1, 0.2], over=(0.12, 0.1))
    f.curve(third, n=90, color="ink")
    g = ph.Frame(b, (0, 1.05), (0, 0.28), box=(0, 0, 4.2, 3.0))
    g.axes(r"\sin^2 2\theta", "", "", "", xticks=[0, 0.5, 1], yticks=[0, 0.1, 0.2], over=(0.12, 0.1))
    g.curve(lambda x: x / 4, n=2, color="ink")
    for (t, y), x in zip(PART, SQ):
        f.point(t, y, color="accent")
        g.point(x, y, color="accent")
    for c, h in ((a, f), (b, g)):
        c.text(h(0, 0.28), "share", pos="above", size="footnotesize", gap=6)
    a.caption, b.caption = "against the angle", "a straight line"
