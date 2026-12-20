"""M2, Chapter 6, fig:weq-string-piece. The free-body diagram of a short piece of a string, from x to x + dx.

The piece bends up (y'' > 0). The rest of the string pulls on each end with the tension F_T along the tangent: at the
left end at the angle theta_1 below the horizontal, pointing to -x, and at the right end at the angle theta_2 above
the horizontal, pointing to +x. The slope is drawn far larger than in the text, where the slopes are small, so that
the angles can be seen.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A short piece of a string that bends upward, between x and x plus d x. At the left end an arrow F T pulls "
       "along the string to the left and down, at the angle theta 1 below a dashed horizontal line. At the right end "
       "an arrow F T pulls along the string to the right and up, at the larger angle theta 2 above a dashed "
       "horizontal line. Below, the two ends are marked on an x axis.")

X1, X2, K, X0 = -1.0, 1.0, 0.18, -2.4


def y(x):
    return 0.6 + K * (x - X0) ** 2


def dy(x):
    return 2 * K * (x - X0)


@figure("m2-06-string-piece", size=(FULL * 0.75, 2.2), alt=ALT)
def string_piece(c):
    xs = np.linspace(X1 - 0.35, X2 + 0.15, 100)
    c.path([(x, y(x)) for x in xs], color="muted", width=1.0, dash="dashed")
    xs = np.linspace(X1, X2, 60)
    c.path([(x, y(x)) for x in xs], color="ink", width=2.0)
    p1, p2 = np.array((X1, y(X1))), np.array((X2, y(X2)))
    t1 = np.array((1, dy(X1))) / math.hypot(1, dy(X1))
    t2 = np.array((1, dy(X2))) / math.hypot(1, dy(X2))
    L = 0.9
    ph.force(c, p1, tuple(-L * t1), color="accent")
    ph.force(c, p2, tuple(L * t2), color="accent")
    c.label(p1 - L * t1, "F_\\mathrm{T}", pos="left", color="accent")
    c.label(p2 + L * t2, "F_\\mathrm{T}", pos="right", color="accent")
    c.segment(p1, p1 + (-0.75, 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment(p2, p2 + (0.75, 0), color="muted", width=style.CTRL, dash="dashed")
    c.angle(tuple(p1), tuple(p1 + (-1, 0)), tuple(p1 - t1), label="\\theta_1", r=22)
    c.angle(tuple(p2), tuple(p2 + (1, 0)), tuple(p2 + t2), label="\\theta_2", r=22)
    c.segment((X1 - 1.0, 0), (X2 + 1.0, 0), color="ink", width=style.AXIS)
    for x, name in ((X1, "x"), (X2, "x + \\mathrm{d}x")):
        c.segment((x, 0), (x, y(x)), color="muted", width=style.CONSTR, dash="dotted")
        c.tick((x, 0), (0, 1))
        c.label((x, 0), name, pos="below", gap=3)
