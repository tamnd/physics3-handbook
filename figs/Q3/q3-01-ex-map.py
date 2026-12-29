"""Q3, Chapter 1, fig:sym-ex-map. The mean spin along x, y and z after two changes, for spins prepared along x, y and z. Simulated:
each mean comes from 400 spins that give +1 or -1, with an expected mean of 0.96 times the exact component.
"""

import os
import random
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import bar  # noqa: E402

IMAGES = [((0, 0, 1), (0, 1, 0), (-1, 0, 0)), ((0, 0, 1), (0, 1, 0), (1, 0, 0))]
rng = random.Random(31)
N = 400
DATA = [[[sum(1 if rng.random() < (1 + 0.96 * v) / 2 else -1 for _ in range(N)) / N for v in row] for row in m] for m in IMAGES]
assert all(abs(d) <= 1 for m in DATA for r in m for d in r)
assert all(abs(d - v) < 0.13 for m, s in zip(DATA, IMAGES, strict=True) for r, w in zip(m, s, strict=True) for d, v in zip(r, w, strict=True))
KIND = (("ink", 0.75, "x"), ("ink", 0.2, "y"), ("accent", 0.55, "z"))
ALT = ("Two bar charts, A and B, with three groups of three bars, for the start along x, y and z. The bars are light grey for x, dark grey for y and red for z. A: in the first "
       "group the red bar is near plus 1, in the second the dark one is near plus 1, in the third the light one is near minus 1. B: the "
       "same, but in the third group the light bar is near plus 1. All other bars are near zero.")


@figure("q3-01-ex-map", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def maps(*cs):
    for c, data, name in zip(cs, DATA, ("change A", "change B"), strict=True):
        f = ph.Frame(c, (0, 3), (-1.2, 1.2), box=(0, 0, 4.4, 3.0))
        f.axes("", "", xticks=[], yticks=[-1, 0, 1], grid=False)
        c.segment(f(0, 0), f(3, 0), color="ink", width=style.AXIS)
        for i, (row, start) in enumerate(zip(data, "xyz", strict=True)):
            for j, (v, (color, k, _)) in enumerate(zip(row, KIND, strict=True)):
                p, q = f(i + 0.25 + 0.25 * j, 0), f(i + 0.25 + 0.25 * j, v)
                bar(c, p[0], p[1], q[1] - p[1], w=0.3, color=color, k=k)
            c.label(f(i + 0.5, -1.2), start, pos="below", size="footnotesize", gap=4)
        for j, (color, k, word) in enumerate(KIND):
            x = 0.35 + 1.2 * j
            c.region([(x, 3.35), (x + 0.28, 3.35), (x + 0.28, 3.63), (x, 3.63)], color=color, k=k, edge="ink")
            c.label((x + 0.33, 3.49), word, pos="right", size="footnotesize")
        c.view(-0.6, 4.6, -0.45, 3.8)
        c.caption = name
