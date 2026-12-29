"""Q2, Chapter 12, fig:vwk-edges. A sharp and a soft edge, and the front factor of a sharp one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import near  # noqa: E402


def s(e):
    return 4 * math.sqrt(e * (1 - e))


assert near(s(0.144), 1.40, 0.005) and near(s(0.5), 2, 1e-12) and min(s(0.072), s(0.928)) > 1 > max(s(0.066), s(0.934))
ALT = ("Picture a: two hills cut in half, with a red line for the energy at half of their height. The first one rises straight up like a wall, the "
       "second one rises along a slope. Dots mark the places where the red line meets them. Picture b: the factor s against the energy as a part of "
       "the height from 0 to 1. The red arch starts at zero, crosses 1 at 0.07, reaches 2 in the middle, and falls back the same way. A dashed line is at 1.")


@figure("q2-12-edges", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def edges(a, b):
    for x, foot, words in ((0, 1.0, "sharp"), (2.4, 1.4, "soft")):
        top = [(x, 0), (x + 1.0, 0), (x + 1.0, 3.0)] if foot == 1.0 else [(x, 0), (x + 0.5, 0), (x + 1.5, 3.0)]
        a.region([*top[1:], (x + 2.0, 3.0), (x + 2.0, 0)], color="ink", k=0.85)
        a.path([*top, (x + 2.0, 3.0)], color="ink", width=style.CURVE)
        a.segment((x, 1.5), (x + 1.0, 1.5), color="accent", width=style.CURVE)
        a.point((x + 1.0, 1.5), color="accent")
        a.text((x + 1.0, -0.1), words, pos="below", gap=3)
    a.label((0, 1.5), "E", pos="above right", color="accent", gap=3)
    f = ph.Frame(b, (0, 1), (0, 2.2), box=(0, 0, 4.4, 3.3))
    f.axes("E/U", "s", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.5, 1, 1.5, 2), over=(0.2, 0.15))
    b.segment(f(0, 1), f(1, 1), color="ink", width=style.VECTOR, dash="dashed")
    es = [(1 - math.cos(math.pi * i / 100)) / 2 for i in range(101)]
    b.curve([f(e, s(e)) for e in es])
    b.text(f(0.5, 2), "sharp", pos="below", color="accent", gap=5)
    b.text(f(0.5, 1), "soft", pos="below", gap=4)
    a.caption, b.caption = "two edges", "the factor"
