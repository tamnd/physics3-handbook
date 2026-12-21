"""F3, Chapter 5, fig:grd-fall-lines. Fall lines of a hill with two tops, and the path of a ball that rolls freely.

The hill two_tops of _f3_05, as grey bands with contour lines every 10 m. The fall lines (accent) are field lines of
-grad h from points 60 m from each top. The first one starts west of the high top, at 194 degrees; it runs west to
the saddle between the tops and there turns north, down the side of the hill.

The dashed curve is a ball that rolls without friction from rest at the same start. For a ball that rolls without
slipping on a gentle slope, the acceleration is -(5/7) g grad h. The ball gains speed, keeps going west past the bend
of the fall line, crosses the saddle and climbs about 9 m up the side of the lower top (asserted), then turns and
runs down to the south-west.
"""

import math

import numpy as np
from _f3_05 import grad, level_label, line_with_arrow, sample, shade, trace, two_tops

from phb.figlib import FULL, figure, style

BOX = (-800.0, 750.0, -500.0, 500.0)
GRID = sample(two_tops, BOX, 150)
LEVELS = list(range(10, 100, 10))
TOPS = ((250.0, 50.0, 60.0, (194, 140, 95, 40, -20, -70, -120)), (-330.0, -60.0, 60.0, (150, 210, 260, 320)))


def fall(x, y):
    return -grad(two_tops, x, y)


def start(top, ang):
    t = math.radians(ang)
    return (top[0] + top[2] * math.cos(t), top[1] + top[2] * math.sin(t))


LINES = [trace(fall, start(top, ang), BOX, h=3.0, least=1e-4) for top in TOPS for ang in top[3]]
S = np.array(start(TOPS[0], 194))


def roll(s, dt=0.05, tmax=200.0):
    """The path of a ball that rolls without friction from rest at s: a = -(5/7) g grad h, by steps of velocity
    Verlet, to the edge of the box."""
    g = 9.81 * 5 / 7
    x0, x1, y0, y1 = BOX
    p, v = np.array(s, float), np.zeros(2)
    a = -g * grad(two_tops, *p)
    pts = [p.copy()]
    for _ in range(int(tmax / dt)):
        p = p + v * dt + 0.5 * a * dt * dt
        a2 = -g * grad(two_tops, *p)
        v = v + 0.5 * (a + a2) * dt
        a = a2
        if not (x0 <= p[0] <= x1 and y0 <= p[1] <= y1):
            break
        pts.append(p.copy())
    return np.array(pts)


BALL = roll(S)
HB = np.array([two_tops(*p) for p in BALL])
_i = int(np.argmax(np.diff(HB) > 0))                      # the first point where the ball starts to climb
_j = _i + int(np.argmax(HB[_i:]))
assert BALL[_i][0] < -40 and BALL[_j][0] < -200           # it climbs west of the saddle, onto the lower top
assert 5.0 < HB[_j] - HB[_i] < 15.0                       # by a few metres: about 9 m
assert LINES[0][-1][1] > 400                              # the first fall line turns north

ALT = ("A contour map of a long hill with two tops, shaded in grey, darker where it is higher, with contour lines "
       "every 10 metres; the higher top is on the right. Coloured curves run out from points near each top, down "
       "the hill, each crossing the contour lines at a right angle; one of them, from a marked start west of the "
       "high top, runs west to the low ground between the tops and turns north. A dashed curve from the same start "
       "runs west on the outside of that bend, past the low ground, climbs a little way up the side of the lower "
       "top, and then turns down to the lower left corner.")


@figure("f3-05-fall-lines", size=(FULL, 3.42), alt=ALT)
def fall_lines(c):
    lines = shade(c, GRID, LEVELS, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    for pts in LINES:
        line_with_arrow(c, pts, color="accent", width=style.VECTOR, at=0.45, head=12.0)
    c.path(BALL, color="ink", width=style.CURVE, dash="dashed")
    c.point(S, color="ink", r=2.0)
    c.text(S + (-10, 15), "start", pos="above left", size="footnotesize", halo=True)
    for lev, near in ((10, (-760, 330)), (30, (520, -420)), (50, (100, -330)), (90, (330, 110))):
        level_label(c, lines[lev], rf"{lev}", near)
    c.text((-330, -60), "top", pos="center", size="footnotesize", halo=True)
    c.text((250, 50), "top", pos="below right", size="footnotesize", halo=True)
