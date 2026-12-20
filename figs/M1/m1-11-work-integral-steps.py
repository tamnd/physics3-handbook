"""M1, Chapter 11, fig:work-integral-steps. A path from A to B near a mass M, replaced by small steps along the radius
and across it. The force of gravity points to M, so it does no work on a step across the radius, and the steps along
the radius add up to the change of r from r_A to r_B, whatever the path."""

import math

from _m1_11 import ball

from phb.figlib import HALF, figure, style

RA, RB = 1.0, 2.3              # the end distances, in the units of the drawing
TA, TB = 115.0, 25.0           # the end angles, in degrees
N = 6                          # the number of steps


def path(t):
    """A curved path from A (t = 0) to B (t = 1): r grows with t, and a bulge makes it go out of the straight line."""
    r = RA + (RB - RA) * t + 0.35 * math.sin(math.pi * t)
    th = math.radians(TA + (TB - TA) * t)
    return r, th


def xy(r, th):
    return (r * math.cos(th), r * math.sin(th))


ALT = ("A mass M at the centre, and a curved path from a point A at a distance r A to a point B at a larger distance "
       "r B. The path is replaced by a staircase of small steps: steps straight out along the radius, and steps "
       "across it on circles about M. An arrow toward M shows the force on a step across: it is at right angles to "
       "the step, so it does no work there.")


@figure("m1-11-work-integral-steps", size=(HALF, 2.4), alt=ALT)
def steps(c):
    ball(c, (0, 0), 0.09, color="muted", k=0.3)
    c.label((0, 0), "M", pos="below left", gap=6)
    c.curve([xy(*path(i / 100)) for i in range(101)], color="muted", width=style.VECTOR, dash="dashed")
    pts = [path(i / N) for i in range(N + 1)]
    stair = [xy(*pts[0])]
    for (r0, t0), (r1, t1) in zip(pts, pts[1:]):
        stair.append(xy(r1, t0))                                     # out along the radius
        for k in range(1, 13):                                       # across, on the circle of radius r1
            stair.append(xy(r1, t0 + (t1 - t0) * k / 12))
    c.path(stair, color="accent", width=style.CURVE)
    A, B = xy(*pts[0]), xy(*pts[-1])
    c.point(A, "A", pos="left")
    c.point(B, "B", pos="right")
    c.helper(xy(0.09, pts[0][1]), A)
    c.label((A[0] / 2, A[1] / 2), "r_A", pos="left", size="small")
    c.helper(xy(0.09, pts[-1][1]), B)
    c.label((B[0] / 2, B[1] / 2), "r_B", pos="below", size="small")
    r3, t3 = pts[3]
    r4, t4 = pts[4]
    mid = xy(r4, (t3 + t4) / 2)
    q = xy(r4 - 0.45, (t3 + t4) / 2)
    c.arrow(mid, q, color="ink", width=style.VECTOR)
    c.label(q, r"\mathbf{F}", pos="below left", size="small")
