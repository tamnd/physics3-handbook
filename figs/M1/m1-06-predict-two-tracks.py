"""M1, Chapter 6, fig:predict-two-tracks. Two tracks from A to B: a straight slope and a curved track that dips below
it and climbs back to B. The answer is in Section 6.4."""

import math

from _m1_06 import box

from phb.figlib import WIDE, figure, style

A, B = (0.0, 3.0), (6.0, 0.6)


def dip(s):
    """The curved track at the parameter s in [0, 1]: the straight line minus a sine dip of depth 1.6."""
    x = A[0] + (B[0] - A[0]) * s
    y = A[1] + (B[1] - A[1]) * s - 1.9 * math.sin(math.pi * s) ** 1.2
    return (x, y)


ALT = ("Two tracks start at the point A on the left and end at the point B, lower on the right. The upper track is a "
       "straight slope. The lower track drops well below it and climbs back up to B. A small block sits at A on each.")


@figure("m1-06-predict-two-tracks", size=(WIDE, 1.9), alt=ALT)
def tracks(c):
    c.segment(A, B, color="ink", width=style.CURVE)
    c.curve([dip(i / 200) for i in range(201)], color="accent")
    c.point(A, "A", pos="above left")
    c.point(B, "B", pos="above right")
    for track in (lambda u: (A[0] + (B[0] - A[0]) * u, A[1] + (B[1] - A[1]) * u), dip):
        p, q = track(0.13), track(0.135)
        ang = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        box(c, p[0], p[1], 0.36, 0.26, angle=ang)
    c.text((3.0, 2.1), "straight", pos="above", size="footnotesize")
    c.text(dip(0.5), "curved", pos="below", size="footnotesize", gap=4)
