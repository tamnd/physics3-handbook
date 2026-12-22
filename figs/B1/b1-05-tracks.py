"""B1, Chapter 5, fig:bik-tracks, Section 1 (the two tracks). The two tracks from the model of _b1_05.py, with the
wheelbase w = 1.0 m, for travel from left to right. At three points of the back track the tangent, drawn forward by
w, ends on the front track: in the model the front contact is the point w ahead along the frame, and the frame
points along the tangent of the back track. The asserts check that each end lies on the front track."""

import math

import numpy as np

from phb.figlib import figure

from _b1_05 import W, tracks

A1, L1 = 0.24, 4.4
K1 = 2 * math.pi / L1


def y(x):
    return A1 * np.sin(K1 * x)


def dy(x):
    return A1 * K1 * np.cos(K1 * x)


XS = np.linspace(-1.2, 7.0, 1641)
BACK, FRONT = tracks(XS, y, dy, W)
TAN = (0.7, 2.25, 4.4)
ENDS = []
for x0 in TAN:
    p = np.array([x0, y(x0)])
    u = np.array([1.0, dy(x0)]) / math.hypot(1.0, dy(x0))
    q = p + W * u
    d = np.hypot(FRONT[:, 0] - q[0], FRONT[:, 1] - q[1]).min()
    assert d < 0.01
    ENDS.append((p, q))

ALT = ("Two tracks seen from above, running from left to right. The back track is a smooth solid curve; the front "
       "track is dashed and swings farther to each side, crossing the back track. At three points of the back "
       "track a short straight line, the tangent, runs forward to the right and ends with a dot on the front track. "
       "The second of these lines is labelled w.")


@figure("b1-05-tracks", size=(4.5, 1.4), alt=ALT)
def tracks_fig(c):
    c.view(0, 6.0, -0.55, 0.55)
    keep = (BACK[:, 0] >= 0) & (BACK[:, 0] <= 6.0)
    c.path(BACK[keep], color="ink", width=1.2)
    keep = (FRONT[:, 0] >= 0) & (FRONT[:, 0] <= 6.0)
    c.path(FRONT[keep], color="accent", width=1.2, dash="dashed")
    for k, (p, q) in enumerate(ENDS):
        c.segment(p, q, color="ink", width=0.8)
        c.point(p, r=1.8)
        c.point(q, color="accent", r=2.0)
        if k == 1:
            c.label((p + q) / 2, "w", pos="below left")
