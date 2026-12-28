"""Q2, Chapter 5, fig:brk-crystal. A crystal with two exits, not to scale, and thirty results with P(+1) = 0.8. SIMULATED
with a fixed seed.
"""

import os
import random
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

DRAW = random.Random(5)
RESULTS = [1 if DRAW.random() < 0.8 else -1 for _ in range(30)]
MEAN = sum(RESULTS) / 30
print(MEAN)
assert 0.45 < MEAN < 0.75 and near(0.8 - 0.2, 0.6, 9)
ALT = ("Picture a: a photon comes from the left to a slanted crystal with a short line, the mark. Two beams "
       "leave it at the right. The upper one ends at a detector labelled plus 1, the lower one at a detector "
       "labelled minus 1. Picture b: thirty results in a row, each a dot at plus 1 or at minus 1. Most dots are "
       "at plus 1. A dashed line shows the mean, close to 0.6.")


@figure("q2-05-crystal", size=(FULL, 1.85), panels=2, alt=ALT)
def crystal_figure(a, b):
    a.region([(1.5, -0.7), (3.0, -0.7), (3.4, 0.9), (1.9, 0.9)], color="muted", k=0.82, edge="ink")
    a.arrow((0, 0), (1.62, 0), color="ink", width=style.VECTOR)
    a.text((0.75, 0), "photon", pos="above", size="footnotesize", gap=3)
    a.segment((1.7, 0), (3.3, 0.5), color="ink", width=style.CTRL, dash="dashed")
    a.segment((1.7, 0), (3.1, -0.3), color="ink", width=style.CTRL, dash="dashed")
    for y, lab, x in ((0.5, "+1", 3.3), (-0.3, "\u22121", 3.1)):
        a.arrow((x, y), (4.6, y), color="accent", width=style.VECTOR)
        a.region([(4.7, y - 0.24), (5.1, y - 0.24), (5.1, y + 0.24), (4.7, y + 0.24)], color="ink", k=0.7, edge="ink")
        a.label((5.1, y), lab.replace("\u2212", "-"), pos="right", size="footnotesize", gap=4)
    a.segment((2.25, 0.62), (2.72, 0.72), color="ink", width=style.CURVE)
    a.text((2.6, 0.9), "mark", pos="above", size="footnotesize", gap=3)
    a.text((4.9, 0.74), "detectors", pos="above", size="footnotesize", gap=3)
    a.view(-0.1, 5.9, -1.0, 1.4)
    g = ph.Frame(b, (0, 31), (-1.25, 1.25), box=(0, 0, 4.4, 2.3))
    g.axes("", "", "", "", xticks=[1, 10, 20, 30], yticks=[-1, 0, 1], over=(0.12, 0.1))
    b.segment(g(0, 0), g(31, 0), color="light", width=style.AXIS)
    b.segment(g(0, MEAN), g(31, MEAN), color="ink", width=style.VECTOR, dash="dashed")
    for i, v in enumerate(RESULTS):
        g.point(i + 1, v, color="accent")
    a.caption, b.caption = "two exits", "thirty results and their mean"
