"""M3, Chapter 4, fig:noe-exr-helix. A helix of radius a that rises by 2 pi b in each turn, in an oblique view, with
its axis. Not to scale."""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

A_, B_, TILT = 0.5, 0.16, 0.22
T = np.linspace(0, 2.5 * 2 * math.pi, 900)
X = A_ * np.cos(T)
Y = B_ * T + TILT * A_ * np.sin(T)
ALT = ("A helix of two and a half turns about a vertical dash-dot axis, drawn in a slanted view. A line marks its "
       "radius a from the axis. A double arrow beside it marks the rise of one turn, 2 pi b.")


@figure("m3-04-exr-helix", size=(2.4, 2.6), alt=ALT)
def exr_helix(a):
    a.segment((0, -0.2), (0, Y.max() + 0.3), color="muted", width=style.CONSTR, dash="dash dot")
    back = np.sin(T) > 0
    edges = np.flatnonzero(np.diff(back.astype(int))) + 1
    for part in np.split(np.arange(T.size), edges):
        a.path(np.stack([X[part], Y[part]], axis=1), color="muted" if back[part[0]] else "series1",
               width=style.CTRL if back[part[0]] else style.CURVE)
    y0 = B_ * 2 * math.pi
    a.segment((0, y0), (A_, y0), color="ink", width=style.CTRL)
    a.label((A_ / 2, y0), "a", pos="below", gap=2)
    ph.dimension(a, (A_ + 0.25, 0), (A_ + 0.25, y0), r"2\pi b", offset=0)
