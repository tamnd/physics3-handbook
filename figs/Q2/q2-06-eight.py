"""Q2, Chapter 6, fig:cmt-eight. Eight wave functions and the product of their spreads.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import HALF, STATES, spreads  # noqa: E402

assert all(abs(spreads(f, {0: 6, 1: 14, 4: 14, 5: 6}.get(i, 1 if i == 3 else HALF)) / p - 1) < 2e-3
           for i, (_, f, _, p) in enumerate(STATES))
ALT = ("Eight columns. On top the shapes of eight wave functions, below them bars for the product of the spreads. The first "
       "five shapes have one hill, and their bars are 0.500, 0.524, 0.568, 0.598 and 0.707, near a dashed line at one half. "
       "The last three have nodes, and their bars are 1.500, 1.670 and 2.627.")


@figure("q2-06-eight", size=(FULL, 3.0), alt=ALT)
def eight(c):
    for i, (name, f, w, p) in enumerate(STATES):
        x = 1.3 * i
        c.segment((x - 0.55, 3.45), (x + 0.55, 3.45), color="muted", width=style.CTRL)
        c.path([(x + 0.55 * t / 60, 3.45 + 0.42 * f(w * t / 60)) for t in range(-60, 61)], color="ink", width=style.VECTOR)
        c.label((x, 4.15), name, pos="center", size="scriptsize")
        c.region([(x - 0.33, 0), (x + 0.33, 0), (x + 0.33, p), (x - 0.33, p)], color="accent", k=0.55, edge="accent")
        c.label((x, p), f"{p:.3f}", pos="above", size="footnotesize", gap=3 if p > 0.55 else 5)
    c.segment((-0.6, 0), (9.7, 0), color="ink", width=style.AXIS)
    c.segment((-0.6, 0.5), (9.7, 0.5), color="ink", width=style.CTRL, dash="dashed")
    c.view(-0.8, 9.8, -0.1, 4.45)
