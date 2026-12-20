"""M2, Chapter 6, fig:weq-pass-through. Two pulses meet, add, and go on unchanged.

A tall narrow upward pulse moves to +x and a wide downward pulse moves to -x on the same string, at four times. The
string (ink) is the sum of the two (dashed, grey), because the wave equation is linear. After the meeting each pulse
has its own shape and speed again.
"""

import numpy as np

from _m2_06 import gauss

from phb.figlib import FULL, figure, style

ALT = ("Four rows for four times, growing downward. Top: a tall narrow bump on the left moves right, and a wide dip "
       "on the right moves left. Second and third rows: the two overlap, and the string is the sum of the two dashed "
       "grey shapes, so part of the bump is cancelled by the dip. Bottom: the bump is on the right and the dip is on "
       "the left, each with its first shape.")

ROW = 0.95
TIMES = (-2.0, -0.4, 0.15, 2.0)


def up(x):
    return 0.62 * gauss(x, 0.3)


def down(x):
    return -0.35 * gauss(x, 0.6)


@figure("m2-06-pass-through", size=(FULL, 2.9), alt=ALT)
def pass_through(c):
    xs = np.linspace(-3.6, 3.6, 721)
    for i, s in enumerate(TIMES):
        y0 = -i * ROW
        c.segment((-3.6, y0), (3.6, y0), color="muted", width=style.CONSTR)
        p, q = up(xs - s), down(xs + s)
        if abs(s) < 1.5:
            c.path([(x, y0 + y) for x, y in zip(xs, p)], color="muted", width=style.CTRL, dash="dashed")
            c.path([(x, y0 + y) for x, y in zip(xs, q)], color="muted", width=style.CTRL, dash="dashed")
        c.path([(x, y0 + y) for x, y in zip(xs, p + q)], color="ink", width=1.5)
        if abs(s) > 1.5:
            c.arrow((s + 0.35, y0 + 0.5), (s + 0.95, y0 + 0.5), color="ink")
            c.arrow((-s - 0.35, y0 - 0.5), (-s - 0.95, y0 - 0.5), color="ink")
        c.label((-3.7, y0), f"t_{i + 1}", pos="left")
