"""M1, Chapter 5, fig:misconception-cm-inside-body. A ring and a boomerang: the centre of mass lies outside the
material."""

import math

from phb.figlib import WIDE, figure, tint

from _m1_05 import cm_mark

ALT = ("Left: a flat ring, with its centre of mass marked at the centre of the hole. Right: a boomerang shaped like "
       "a wide V, with its centre of mass marked in the empty space between its two arms.")

ARM, THICK, HALF_ANGLE = 2.0, 0.4, 55.0


def arm_polygon(s):
    """One arm of the boomerang: a band of width THICK from the vertex (0, 0) along the direction s * HALF_ANGLE
    from the downward vertical."""
    a = math.radians(-90 + s * HALF_ANGLE)
    d = (math.cos(a), math.sin(a))
    n = (-d[1] * THICK / 2, d[0] * THICK / 2)
    end = (ARM * d[0], ARM * d[1])
    return [(n[0], n[1]), (end[0] + n[0], end[1] + n[1]), (end[0] - n[0], end[1] - n[1]), (-n[0], -n[1])], d


@figure("m1-05-misconception-cm-inside-body", size=(WIDE, 1.9), panels=2, alt=ALT)
def outside(a, b):
    a.circle((0, 0), 1.2, color="series1", fill=tint("series1", 0.65))
    a.circle((0, 0), 0.75, color="series1", fill="white")
    cm_mark(a, (0, 0), r=0.12, label="\\mathrm{CM}")
    a.caption = "ring"
    # the boomerang: two equal arms; the centre of mass is the mean of their midpoints (the overlap is small)
    mids = []
    for s in (-1, 1):
        pts, d = arm_polygon(s)
        b.polygon(pts, color="series2", fill=tint("series2", 0.65))
        mids.append((ARM / 2 * d[0], ARM / 2 * d[1]))
    b.circle((0, 0), THICK / 2, color="series2", fill=tint("series2", 0.65))
    cm = ((mids[0][0] + mids[1][0]) / 2, (mids[0][1] + mids[1][1]) / 2)
    inner = -THICK / 2 / math.sin(math.radians(HALF_ANGLE))
    assert cm[1] < inner - 0.2
    cm_mark(b, cm, r=0.12, label="\\mathrm{CM}", pos="below")
    b.caption = "boomerang"
