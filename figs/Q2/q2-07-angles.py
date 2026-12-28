"""Q2, Chapter 7, fig:agm-angles. The distance and the two angles of a point, and a small patch on a ball.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import ball, flat  # noqa: E402

T, F = 50, 65
ALT = ("Picture a: three axes x, y and z. A red line r leads from the origin to a point. An arc from the axis z to this line is "
       "the angle theta. Below the point a dashed line goes down to the plane, and an arc in the plane from the axis x is the "
       "angle phi. Picture b: a ball with circles around the axis and lines from pole to pole. One of the fields is red. Its "
       "upright side is d theta and its lower side sine theta d phi.")


@figure("q2-07-angles", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def angles(a, b):
    for e, n, pos in (((2.2, 0, 0), "x", "below left"), ((0, 2.1, 0), "y", "right"), ((0, 0, 2.0), "z", "above")):
        a.arrow((0, 0), flat(e), color="ink", width=style.AXIS)
        a.label(flat(e), n, pos=pos, size="footnotesize")
    p = ball(T, F, 2.0)
    foot = (p[0], p[1], 0)
    a.segment((0, 0), flat(foot), color="muted", width=style.CTRL, dash="dashed")
    a.segment(flat(foot), flat(p), color="muted", width=style.CTRL, dash="dashed")
    a.segment((0, 0), flat(p), color="accent", width=style.CURVE)
    a.point(flat(p), color="accent", r=2.6)
    a.path([flat(ball(t, F, 0.8)) for t in range(0, T + 1, 2)], color="ink", width=style.VECTOR)
    a.path([flat(ball(90, f, 0.8)) for f in range(0, F + 1, 2)], color="ink", width=style.VECTOR)
    a.label(flat(ball(T / 2, F, 0.8)), r"\theta", pos="above", size="footnotesize", gap=3)
    a.label(flat(ball(90, F / 2, 0.8)), r"\phi", pos="below", size="footnotesize", gap=4)
    q = flat(p)
    a.label((0.62 * q[0], 0.62 * q[1]), "r", pos="below right", size="footnotesize", gap=3)

    r, up = 1.9, 25

    def on(t, f):
        return flat(ball(t, f, r), side=0, up=up)

    def seen(t, f):
        x, y, z = ball(t, f)
        e = math.radians(up)
        return x * math.cos(e) + z * math.sin(e) > 0

    b.circle((0, 0), r, color="ink", width=style.VECTOR)
    lines = [[(t, f) for f in range(-180, 181, 4)] for t in range(20, 180, 20)] + [[(t, f) for t in range(0, 181, 4)] for f in range(-180, 180, 20)]
    for line in lines:
        part = []
        for t, f in line:
            if seen(t, f):
                part.append(on(t, f))
            elif len(part) > 1:
                b.path(part, color="muted", width=style.GRID)
                part = []
            else:
                part = []
        if len(part) > 1:
            b.path(part, color="muted", width=style.GRID)
    t0, t1, f0, f1 = 60, 80, 20, 40
    edge = [(t0, f) for f in range(f0, f1 + 1, 2)] + [(t, f1) for t in range(t0, t1 + 1, 2)]
    edge += [(t1, f) for f in range(f1, f0 - 1, -2)] + [(t, f0) for t in range(t1, t0 - 1, -2)]
    b.region([on(t, f) for t, f in edge], color="accent", k=0.55, edge="accent")
    m = on(70, f1)
    b.segment(m, (2.25, m[1] + 0.25), color="muted", width=style.CTRL)
    b.label((2.25, m[1] + 0.25), r"\mathrm{d}\theta", pos="right", size="footnotesize", gap=2)
    m = on(t1, 30)
    b.segment(m, (1.75, -1.55), color="muted", width=style.CTRL)
    b.label((1.75, -1.55), r"\sin\theta\,\mathrm{d}\phi", pos="right", size="footnotesize", gap=2)
    b.point(on(0, 0), color="ink", r=1.8)
    b.label(on(0, 0), r"\theta = 0", pos="above", size="footnotesize", gap=7)
    a.caption, b.caption = "a point", "a patch on a ball"
