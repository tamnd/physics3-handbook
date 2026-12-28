"""Q2, Chapter 7, fig:agm-opening. The first nine radio lines of carbon monoxide, and the molecule that turns.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import CO  # noqa: E402

LINES = [(f / 1000, f / CO[0][1]) for _, f in CO[:9]]
assert len(LINES) == 9 and abs(LINES[8][1] - 8.995) < 0.0005
ALT = ("A line with the frequency from 0 to 1100 gigahertz. Nine red lines of the same height stand at equal distances, the "
       "first at 115. The numbers above them are 1, 2.000, 3.000, 4.000, 4.999, 5.999, 6.998, 7.997 and 8.995. Below: a "
       "dumbbell with a dark ball C and a light ball O in seven positions, each turned a little more than the one before.")


@figure("q2-07-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    k = 9.4 / 1100
    c.arrow((0, 0), (9.9, 0), color="ink", width=style.AXIS)
    for f in range(0, 1100, 200):
        c.tick((k * f, 0), (0, 1))
        c.label((k * f, 0), str(f), pos="below", size="footnotesize", gap=3, tick=True)
    c.label((9.9, 0), r"\nu\ (\mathrm{GHz})", pos="below", size="footnotesize", gap=3)
    for f, q in LINES:
        c.segment((k * f, 0), (k * f, 1.25), color="accent", width=style.CURVE)
        c.label((k * f, 1.25), "1" if q == 1 else f"{q:.3f}", pos="above", size="footnotesize", gap=3)
    for i in range(7):
        x, y, t = 0.9 + 1.3 * i, -1.75, math.radians(20 + 30 * i)
        p, q = (x - 0.36 * math.cos(t), y - 0.36 * math.sin(t)), (x + 0.28 * math.cos(t), y + 0.28 * math.sin(t))
        c.segment(p, q, color="ink", width=style.CURVE)
        c.circle(p, 0.17, color="ink", fill="ink!55")
        c.circle(q, 0.19, color="ink", fill="white")
        if i == 0:
            c.text(p, "C", pos="below left", size="footnotesize", gap=6)
            c.text(q, "O", pos="above right", size="footnotesize", gap=6)
        if i < 6:
            c.arrow((x + 0.55, y), (x + 0.75, y), color="muted", width=style.CTRL)
