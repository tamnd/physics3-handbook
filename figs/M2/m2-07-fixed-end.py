"""M2, Chapter 7, fig:trw-fixed-end. A pulse at a fixed end, and the image pulse that explains it.

The string ends at a wall at x = 0. Beyond the wall a second string is imagined, with a pulse upside down that moves
to the left (grey, dashed). The real string (ink) is the sum of the two where x < 0, and the sum is zero at x = 0 at
every time, which is the condition of a fixed end. Three times: before, while the two overlap, and after.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Three rows, time growing downward, of a string that ends at a wall on the right. Beyond the wall a dashed "
       "grey string carries an upside-down image pulse that moves left while the real pulse moves right. In the "
       "middle row the two overlap at the wall and the string there stays at zero. In the bottom row the real string "
       "carries the pulse upside down, moving left.")

H, W, ROW = 0.42, 0.35, 1.0
TIMES = (-1.4, -0.15, 1.4)


def g(s):
    return H * np.exp(-(s / W) ** 2)


@figure("m2-07-fixed-end", size=(FULL, 2.6), alt=ALT)
def fixed_end(c):
    xs = np.linspace(-3.0, 0, 400)
    xg = np.linspace(0, 2.4, 300)
    for i, t in enumerate(TIMES):
        y0 = -i * ROW
        ph.wall(c, 0, y0 - 0.45, y0 + 0.5, side="right")
        inc, img = g(xs - t), -g(-xs - t)
        c.path(list(zip(xg, y0 + g(xg - t))), color="muted", width=style.CTRL, dash="dashed")
        c.path(list(zip(xg, y0 - g(-xg - t))), color="muted", width=style.CTRL, dash="dashed")
        c.path(list(zip(xs, y0 + inc + img)), color="ink", width=1.4)
        c.label((-3.1, y0), "t_{%d}" % (i + 1), pos="left")
    c.text((1.4, 0.55), "image", pos="above", color="mutedtext")
