"""M2, Chapter 7, fig:trw-free-end. A pulse at a free end: a light ring that slides on a smooth pole.

The image pulse beyond the end is upright (grey, dashed), so the slope of the sum is zero at x = 0 at every time: the
pole pulls only along x, and the end has no mass. While the pulse turns, the end rises to twice the height of the
pulse (sims/M2/string finds 2.000000). Three times: before, at the turn, and after.
"""

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Three rows, time growing downward, of a string whose right end is a small ring on a vertical pole. Beyond "
       "the pole a dashed grey string carries an upright image pulse that moves left. In the middle row the two meet "
       "at the pole and the ring rises to twice the height of the pulse. In the bottom row the real string carries "
       "the pulse upright, moving left.")

H, W, ROW = 0.30, 0.35, 1.05
TIMES = (-1.4, 0.0, 1.4)


def g(s):
    return H * np.exp(-(s / W) ** 2)


@figure("m2-07-free-end", size=(FULL, 2.9), alt=ALT)
def free_end(c):
    xs = np.linspace(-3.0, 0, 400)
    xg = np.linspace(0, 2.4, 300)
    for i, t in enumerate(TIMES):
        y0 = -i * ROW
        c.segment((0.06, y0 - 0.35), (0.06, y0 + 0.75), color="ink", width=1.6)
        c.path(list(zip(xg, y0 + g(xg - t))), color="muted", width=style.CTRL, dash="dashed")
        c.path(list(zip(xg, y0 + g(-xg - t))), color="muted", width=style.CTRL, dash="dashed")
        ys = y0 + g(xs - t) + g(-xs - t)
        c.path(list(zip(xs, ys)), color="ink", width=1.4)
        c.circle((0.06, ys[-1]), 0.06, color="ink", width=0.8)
        c.label((-3.1, y0), "t_{%d}" % (i + 1), pos="left")
    c.segment((-0.5, -ROW + 2 * H), (-0.12, -ROW + 2 * H), color="muted", width=style.CONSTR)
    c.label((-0.5, -ROW + 2 * H), "2h", pos="left")
    c.segment((-1.6, H), (-1.2, H), color="muted", width=style.CONSTR)
    c.label((-1.2, H), "h", pos="right")
    c.text((1.4, 0.4), "image", pos="above", color="mutedtext")
    c.text((0.06, 0.75), "ring on a pole", pos="above")
