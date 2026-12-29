"""Q2, Chapter 11, fig:ptb-step-error. The lowest level of a box with a step against the height of the step, in units of the old level.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import E1, levels, near  # noqa: E402

VS = [12 * i / 60 for i in range(1, 61)]
EXACT = [(0, 1)] + [(v, levels([(0.5, 0.0), (0.5, v * E1)], 1)[0] / E1) for v in VS]
assert all(e < 4 for _, e in EXACT) and near(dict(EXACT)[2.0], 1 + 1 - 4 / 16, 0.02), dict(EXACT)[2.0]
ALT = ("The lowest level against the height of the step, from 0 to 12, both in units of the level without a step. All three curves start at 1. "
       "The dashed line rises straight to 7. The black curve bends away from it and goes toward the grey line at 4. The red curve stays "
       "close to the black one up to about 2, reaches 2 at the height 4 and falls back to 1 at 8.")


@figure("q2-11-step-error", size=(FULL, 2.9), alt=ALT)
def error(c):
    g = ph.Frame(c, (0, 12), (0, 6), box=(0, 0, 9, 4.6))
    g.axes("V/E_1", "E/E_1", "", "", xticks=range(0, 13, 2), yticks=range(7)[:7], over=(0.3, 0.25))
    c.segment(g(0, 4), g(12, 4), color="muted", width=style.AXIS)
    c.text(g(0.15, 4), "the level of a box of half the length", pos="above right", color="muted", gap=3)
    c.path([g(0, 1), g(10, 6)], color="ink", width=style.AXIS, dash="dashed")
    c.path([g(v, 1 + v / 2 - v * v / 16) for v in (i / 10 for i in range(0, 94))], color="accent", width=style.CURVE)
    c.path([g(v, e) for v, e in EXACT], color="ink", width=style.CURVE)
    c.text(g(8.0, 5.45), "the guess", pos="left", gap=8)
    c.text(g(7.7, 1.55), "with the correction", pos="right", color="accent", gap=7)
    c.text(g(11, 2.95), "exact", pos="above", gap=6)
