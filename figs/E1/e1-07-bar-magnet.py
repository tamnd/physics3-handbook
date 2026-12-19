"""E1, Chapter 7, fig:mag-bar-magnet. Iron filings and the field lines of a bar magnet, computed.

The magnet is a model: a solenoid of 24 circular loops of radius 0.32 along the axis from x = -1 to x = 1, with the
north end at x = 1. Its field comes from the Biot-Savart law (_e1_07.biot_savart), which Chapter 8 derives; outside,
the field of a bar magnet of the same shape is the same. (a) Short strokes along B on a grid, as iron filings lie.
(b) Field lines traced with RK4 steps along B/|B| from points inside the magnet, in both directions, so each line
closes through the magnet from S to N. Compass needles at four points point along B; the north end is black.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from _e1_07 import biot_savart, line_arrow, solenoid, trace

PIECES = solenoid(length=2.0, a=0.32, loops=24, n=40)
BOX = (-2.6, 2.6, -1.7, 1.7)


def field(X, Y):
    """B in the drawing: X along the axis of the magnet, Y across it."""
    b = biot_savart(PIECES, (Y, 0.0, X))
    return np.array([b[2], b[0]])


def inside(X, Y, pad=0.0):
    return abs(X) <= 1.0 + pad and abs(Y) <= 0.32 + pad


# the field on the axis outside the N end points away from it, and beside the middle it points from N to S
assert field(1.6, 0.0)[0] > 0 and field(0.0, 1.0)[0] < 0

ALT = ("Two panels with the same bar magnet, north pole N on the right and south pole S on the left. In the first, "
       "short strokes like iron filings follow curves from one end of the magnet round to the other. In the second, "
       "computed field lines leave the north end, curve round through the space outside, and enter the south end; "
       "inside the magnet they run from S to N, so each line is closed. The lines crowd together near the ends. "
       "Four small compass needles point along the lines.")


def magnet(c):
    c.polygon([(0, -0.32), (1, -0.32), (1, 0.32), (0, 0.32)], fill=tint("ink", 0.88), color="ink", width=style.VECTOR)
    c.polygon([(-1, -0.32), (0, -0.32), (0, 0.32), (-1, 0.32)], fill="white", color="ink", width=style.VECTOR)
    c.text((0.5, 0), "N", pos="center")
    c.text((-0.5, 0), "S", pos="center")


def needle(c, p, L=0.24, w=0.065):
    b = field(*p)
    u = b / np.linalg.norm(b)
    n = np.array([-u[1], u[0]])
    p = np.asarray(p, float)
    c.polygon([p + L * u, p + w * n, p - w * n], fill="ink", color="ink", width=style.CTRL)
    c.polygon([p - L * u, p + w * n, p - w * n], fill="white", color="ink", width=style.CTRL)


def closed_line(y0):
    start = (0.0, y0)
    fwd = trace(field, start, h=0.03, nmax=900, box=BOX, sign=1.0,
                stop=lambda x, y: math.hypot(x - start[0], y - start[1]) < 0.03)
    if BOX[0] < fwd[-1][0] < BOX[1] and BOX[2] < fwd[-1][1] < BOX[3]:
        return np.vstack([fwd, [start]]), True
    back = trace(field, start, h=0.03, nmax=900, box=BOX, sign=-1.0)
    return np.vstack([back[::-1], fwd[1:]]), False


@figure("e1-07-bar-magnet", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def bar(a, b):
    for c in (a, b):
        c.view(*BOX)
    # (a) filings
    for X in np.arange(-2.4, 2.41, 0.2):
        for Y in np.arange(-1.5, 1.51, 0.2):
            if inside(X, Y, 0.08):
                continue
            f = field(X, Y)
            u = f / np.linalg.norm(f)
            p = np.array([X, Y])
            a.segment(p - 0.07 * u, p + 0.07 * u, color="ink", width=style.CTRL)
    magnet(a)
    a.caption = "iron filings"

    # (b) field lines, drawn over the magnet so that their parts inside show
    magnet(b)
    for y0 in (0.04, 0.1, 0.16, 0.22, 0.27):
        for s in (1, -1):
            pts, closed = closed_line(s * y0)
            b.curve(pts, color="accent", width=style.VECTOR)
            # an arrow outside the magnet, where the line is farthest from the axis
            k = int(np.argmax(np.abs(pts[:, 1])))
            frac = k / (len(pts) - 1)
            line_arrow(b, pts, at=frac, color="accent", size=0.1)
    for p in ((0.0, 1.05), (1.75, 0.0), (-1.75, 0.0), (1.45, 0.85)):
        needle(b, p)
    b.caption = "field lines"
