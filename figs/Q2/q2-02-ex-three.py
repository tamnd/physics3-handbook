"""Q2, Chapter 2, fig:sst-ex-three. Three equal wells in a row, with the bump of a single well in each: the amplitudes
are u, v and w (exr:sst-three-wells).
"""

import math

from phb.figlib import WIDE, figure, style

ALT = ("Three equal wells side by side with walls of the same height. One line at the same level crosses the "
       "three wells. In each well stands one bump with short tails. The bumps are marked u, v and w.")


@figure("q2-02-ex-three", size=(WIDE, 1.7), alt=ALT)
def ex_three(c):
    w, b, h = 1.5, 0.8, 2.3
    path, x = [(-1.0, h), (0, h)], 0.0
    for k, name in enumerate("uvw"):
        path += [(x, 0), (x + w, 0), (x + w, h)]
        mid = x + w / 2
        c.segment((x, 0.45), (x + w, 0.45), color="muted", width=style.CTRL, dash="dashed")
        pts = []
        for i in range(121):
            s = -1.15 + 2.3 * i / 120
            t = 1.1 * s if abs(s) < 0.75 else 0.825
            pts.append((mid + s, 0.45 + 1.1 * math.cos(t) * math.exp(-5 * max(0.0, abs(s) - 0.75))))
        c.path(pts, color="accent", width=style.CURVE)
        c.label((mid, 1.55), name, pos="above", gap=3)
        x += w + b
        path.append((x, h) if k < 2 else (x + 0.2, h))
    c.path(path, color="ink", width=style.CURVE)
