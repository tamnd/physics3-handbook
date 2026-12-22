"""E1, Chapter 7, fig:mag-cyclotron. A cyclotron from above, not to scale.

Two D's, the top and the bottom halves of a flat round box, with a gap along y = 0. B into the page, so a proton
goes round against the turn of a clock: it goes up across the gap on the right and down across it on the left. It
gains the same energy at each crossing, so the radius of the k-th half circle is r0 sqrt(k). The last arc stops
at 3/4 of a turn, where the proton is led out along the tangent. The centres move a
little at each crossing: a half circle in the top D runs from its right end to its left end, and the next one in
the bottom D starts below that left end.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from _e1_07 import crosses

RD, G, R0, N = 2.0, 0.12, 0.4, 12


def spiral():
    pts, x = [], R0             # start at the right end of the first half circle, crossing up
    for k in range(1, N + 1):
        r = R0 * math.sqrt(k)
        if k % 2:               # the top D, from the right end to the left end
            cx = x - r
            t = np.linspace(0, math.pi, 60)
            pts += list(np.stack([cx + r * np.cos(t), G / 2 + r * np.sin(t)], axis=1))
            x = cx - r
        else:                   # the bottom D, from the left end to the right end; the last one stops early
            cx = x + r
            t = np.linspace(math.pi, 1.75 * math.pi if k == N else 2 * math.pi, 60)
            pts += list(np.stack([cx + r * np.cos(t), -G / 2 + r * np.sin(t)], axis=1))
            x = cx + r
    return np.array(pts)


PATH = spiral()
assert np.max(np.hypot(PATH[:, 0], PATH[:, 1])) < RD

ALT = ("A cyclotron seen from above: two hollow half discs, the D's, with a narrow gap between them, in a field B "
       "into the page shown by crosses. An alternating voltage source is joined to the two D's. A proton starts "
       "at S near the centre and moves on half circles that grow larger each time it crosses the gap, in a spiral "
       "against the turn of a clock, until it leaves at the edge.")


@figure("e1-07-cyclotron", size=(WIDE, 2.7), alt=ALT)
def cyclotron(c):
    t = np.linspace(0, math.pi, 120)
    top = np.vstack([np.stack([RD * np.cos(t), G / 2 + RD * np.sin(t)], axis=1)])
    c.polygon(top, color="ink", width=style.VECTOR)
    c.polygon(top * np.array([1, -1]), color="ink", width=style.VECTOR)
    crosses(c, -1.75, 1.75, -1.75, 1.75, step=0.5, size=0.04, color="accent",
            skip=lambda x, y: math.hypot(x, y) > RD - 0.15 or abs(y) < 0.2
            or float(np.min(np.hypot(PATH[:, 0] - x, PATH[:, 1] - y))) < 0.09)
    c.curve(PATH, color="ink", width=style.VECTOR)
    c.point((R0, 0), r=2.0, color="accent")
    c.label((R0, 0), "S", pos="below right")
    # the exit: on along the tangent from the end of the last arc, out of the D
    d = PATH[-1] - PATH[-2]
    d = d / np.linalg.norm(d)
    c.arrow(PATH[-1], PATH[-1] + 1.0 * d, color="ink", width=style.VECTOR)
    # the source of alternating voltage
    sx = RD + 0.9
    c.path([(RD * 0.98, 0.5), (sx, 0.5), (sx, 0.28)], color="ink", width=style.VECTOR)
    c.path([(RD * 0.98, -0.5), (sx, -0.5), (sx, -0.28)], color="ink", width=style.VECTOR)
    c.circle((sx, 0), 0.28, color="ink", width=style.VECTOR, fill="white")
    c.label((sx, 0), r"\sim", pos="center")
    c.label((sx + 0.3, 0), r"\Delta V", pos="right")
    c.label((-RD, RD * 0.85), r"\mathbf{B}", pos="left", color="accent")
