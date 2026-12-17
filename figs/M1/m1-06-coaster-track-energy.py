"""M1, Chapter 6, fig:coaster-track-energy (moving figure coaster-track-energy). A car starts from rest at the top of a
track of height 1 (in units of the start height) and runs to the right. At five points, bars give K, U and the
internal energy E_int made by friction, as shares of the mechanical energy E0 = m g h0 at the start. The static
drawing has a weak friction: E_int grows in proportion to the path length and reaches 12 percent of E0 at the end. On
the site the reader moves the car and sets the friction to zero or more; with zero friction K + U = E0 at every point.
"""

import math

from _m1_06 import bars, box

from phb.figlib import FULL, figure, style, tint

KNOTS = [(0.0, 1.0), (1.3, 0.08), (2.6, 0.66), (3.7, 0.22), (4.9, 0.48), (6.2, 0.04)]
LOSS = 0.12  # share of E0 lost to friction over the whole track
H = 1.9      # drawing units for a height of 1


def y(x):
    for (x0, y0), (x1, y1) in zip(KNOTS, KNOTS[1:]):
        if x0 <= x <= x1:
            s = (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2
    return KNOTS[-1][1]


XS = [KNOTS[0][0] + (KNOTS[-1][0] - KNOTS[0][0]) * i / 600 for i in range(601)]


def arclen(x):
    s, px, py = 0.0, XS[0], H * y(XS[0])
    for xx in XS[1:]:
        if xx > x:
            break
        s += math.hypot(xx - px, H * y(xx) - py)
        px, py = xx, H * y(xx)
    return s


TOTAL = arclen(XS[-1])
POINTS = [0.0, 1.3, 2.6, 3.7, 6.2]
DATA = []
for x in POINTS:
    eint = LOSS * arclen(x) / TOTAL
    u = y(x)
    DATA.append((1 - u - eint, u, eint))
assert all(k >= -1e-9 for k, _, _ in DATA)
assert all(abs(sum(d) - 1) < 1e-12 for d in DATA)

ALT = ("A roller coaster track with three hills of falling height drawn from left to right. A car sits at five "
       "points: the start at the top of the first hill, the first valley, the second hill, the second valley and the "
       "end. Below each point a group of three bars gives the kinetic energy K, the potential energy U and the "
       "internal energy from friction. A dashed line at the height of the energy at the start runs over all the "
       "groups. U follows the height of the track, K is large in the valleys, and the friction bar grows slowly from "
       "zero to about one eighth of the total.")


@figure("m1-06-coaster-track-energy", size=(FULL, 2.9), alt=ALT)
def coaster(c):
    base = 1.55
    c.segment((-0.4, base), (6.7, base), color="muted", width=style.CONSTR)
    pts = [(x, base + H * y(x)) for x in XS]
    c.path(pts, color="ink", width=style.CURVE)
    for i, x in enumerate(POINTS):
        h = 1e-3
        slope = H * (y(min(x + h, 6.2)) - y(max(x - h, 0.0))) / (min(x + h, 6.2) - max(x - h, 0.0))
        ang = math.degrees(math.atan(slope))
        box(c, x, base + H * y(x), 0.34, 0.18, angle=ang, fill=tint("muted", 0.5))
        c.label((x, base + H * y(x) + 0.2), str(i + 1), pos="above", math=False, size="footnotesize")
    scale = 1.0
    for i, (x, d) in enumerate(zip(POINTS, DATA)):
        x0 = min(max(x - 0.34, -0.3), 5.75)
        bars(c, x0, 0.0, d, ["series1", "series2", "series3"],
             ["K", "U", r"E_\text{int}"] if True else [None] * 3, scale, w=0.18, gap=0.05)
        c.label((x0 + 0.33, 1.0), str(i + 1), pos="above", math=False, size="footnotesize", gap=1.0)
    c.segment((-0.4, scale), (6.4, scale), color="muted", width=style.CONSTR, dash="dashed")
    c.label((6.4, scale), r"E_0", pos="right", size="footnotesize")
