"""E1, Chapter 7, fig:mag-exr-any-loop. A flat loop of any shape cut into thin rectangles (exr:mag-any-loop).

Each rectangle carries the current I round it in the same sense as the loop. On the side that two neighbouring
rectangles share, their currents are opposite and cancel, so the rectangles together carry the current of the loop
round its edge (up to the steps, which vanish as the rectangles get thinner). Their moments add to I A n.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style


def r_of(phi):
    return 1.0 + 0.22 * math.cos(2 * phi) + 0.08 * math.sin(3 * phi)


PHI = np.linspace(0, 2 * math.pi, 400)
EDGE = np.array([[r_of(p) * math.cos(p), r_of(p) * math.sin(p)] for p in PHI])
XS = np.linspace(EDGE[:, 0].min() + 0.04, EDGE[:, 0].max() - 0.04, 8)


def span(x):
    """The lowest and highest y of the loop over the column at x."""
    near = EDGE[np.abs(EDGE[:, 0] - x) < 0.03]
    return near[:, 1].min(), near[:, 1].max()


# the area of the staircase is close to the area of the loop
area_loop = 0.5 * sum(r_of(p) ** 2 for p in PHI[:-1]) * (PHI[1] - PHI[0])
area_steps = sum((XS[k + 1] - XS[k]) * (lambda s: s[1] - s[0])(span((XS[k] + XS[k + 1]) / 2))
                 for k in range(len(XS) - 1))
assert abs(area_steps / area_loop - 1) < 0.12

ALT = ("A flat loop of a curved shape, cut into seven thin vertical rectangles side by side. Each rectangle has a "
       "small arrow that goes round it anticlockwise. On the side that two neighbouring rectangles share, one arrow "
       "points up and the other points down, so the two currents cancel. Only the currents on the outer edge are "
       "left, and they go round the loop.")


@figure("e1-07-exr-any-loop", size=(WIDE * 0.7, 2.4), alt=ALT)
def any_loop(c):
    c.path(EDGE, color="ink", width=1.4, closed=True)
    for k in range(len(XS) - 1):
        x0, x1 = XS[k], XS[k + 1]
        y0, y1 = span((x0 + x1) / 2)
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="muted", width=style.CTRL)
        xm = (x0 + x1) / 2
        c.arc((xm, (y0 + y1) / 2), 0.08, 120, 420, color="accent", width=style.CTRL, arrow="->")
    # the shared side of the middle two rectangles: opposite currents
    x = XS[4]
    c.arrow((x - 0.05, 0.3), (x - 0.05, 0.7), color="accent", width=style.CTRL)
    c.arrow((x + 0.05, 0.7), (x + 0.05, 0.3), color="accent", width=style.CTRL)
    c.label((1.1, 0.7), "I", pos="right", color="accent")
    t = np.radians(np.linspace(30, 55, 20))
    c.path(np.stack([1.12 * np.cos(t) * 1.05, 1.12 * np.sin(t) * 1.05], axis=1), color="accent", width=1.2,
           arrow="->")
