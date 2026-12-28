"""Q2, Chapter 5, fig:brk-hands. The two hands of the energy basis of ammonia, and the chance to find the nitrogen atom above.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

OVER = 20.94  # ps
assert near(6.62607015e-34 / (2 * 98.7e-6 * 1.602176634e-19) * 1e12, 20.95, 1)
ALT = ("Picture a: four clock faces in a row. Each has a black hand that points to the right and a red one. At the time 0 "
       "both agree. Then the red hand has turned clockwise by 60, 120 and 180 degrees. Picture b: a curve against the "
       "time from 0 to 42 picoseconds. It starts at 1, falls to 0 at 21 and is back at 1 at 42. Four dots mark the "
       "times of the clocks.")


@figure("q2-05-hands", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def hands(a, b):
    for i in range(4):
        x, y, t = 1.25 * (i % 2) * 2, 2.6 - 2.6 * (i // 2), -60 * i
        a.circle((x, y), 0.9, color="muted", width=style.AXIS)
        a.arrow((x, y), (x + 0.86, y), color="ink", width=style.CURVE)
        r = 0.62
        a.arrow((x, y), (x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))), color="accent", width=style.CURVE)
        a.text((x, y - 0.9), f"{round(OVER * i / 3)} ps", pos="below", size="footnotesize", gap=3)
    a.view(-1.0, 3.5, -1.4, 3.6)
    g = ph.Frame(b, (0, 42), (0, 1.1), box=(0, 0, 4.2, 3.0))
    g.axes("t", r"P_\mathrm{a}", "ps", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    g.curve(lambda t: math.cos(math.pi * t / (2 * OVER)) ** 2, n=120, color="accent")
    for i in range(4):
        g.point(OVER * i / 3, math.cos(math.pi * i / 6) ** 2, color="ink")
    a.caption, b.caption = "the hands", "above the plane"
