"""Q2, Chapter 13, fig:tdp-ex-shapes. Four pushes with the same total push, for the exercise.
"""

import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
TAP = 0.08  # the length of a tap in periods
SHAPES = {"A": [(0, TAP, 1 / TAP)], "B": [(0, 1, 1)], "C": [(0, 0.5, 2)], "D": [(0, TAP, 0.5 / TAP), (0.5, 0.5 + TAP, 0.5 / TAP)]}
assert all(abs(sum((q - p) * h for p, q, h in s) - 1) < 1e-9 for s in SHAPES.values())
ALT = ("Four graphs of a force against the time from 0 to 1.2 periods. A: one tall narrow block at zero. B: a low block from 0 to 1. C: a block from 0 to one half, "
       "twice as high as in B. D: two narrow blocks at zero and at one half, half as high as in A.")


@figure("q2-13-ex-shapes", size=(FULL, 3.2), panels=4, cols=2, alt=ALT)
def shapes(*cs):
    for c, (name, blocks) in zip(cs, SHAPES.items()):
        f = ph.Frame(c, (-0.1, 1.25), (0, 13.5), box=(0, 0, 4.6, 2.2))
        f.axes("t/T_0", "F", "", "", xticks=(0, 0.5, 1), yticks=(), grid=False, over=(0.15, 0.1))
        for p, q, h in blocks:
            c.region([f(p, 0), f(q, 0), f(q, h), f(p, h)], color="accent", k=0.6, edge="accent")
        c.caption = f"push {name}"
