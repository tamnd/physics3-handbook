"""S15, Chapter 7, fig:mom-ballistic (ex:mom-robins), the positive direction to the right. A block of mass M hangs
from a hatched ceiling on a string of length L. (a) Before: a ball of mass m moves to the right at v, its momentum
m v an arrow with a hollow head. (b) Right after the hit: the ball is in the block, the string still vertical, the
block moves at v', and its momentum (m + M) v' has the same length as m v. (c) The top of the swing: the block,
turned with its string by TH_DRAW of _s15_07f.py (larger than Robins's swing, so that h can be seen), has risen by h
above its lowest place, drawn dashed; the chord c joins the two places of the middle of the block.
"""

import math

import numpy as np

from _s15_03a import open_arrow
from _s15_06a import mom_arrow, positive
from _s15_07f import TH_DRAW

from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 1.2                     # the string, to the middle of the block
BW, BH = 0.42, 0.26         # the block
R = 0.055                   # the ball
KP = 0.62                   # the length of each momentum arrow

ALT = ("Three panels. (a) A block marked M hangs at rest on a string from a hatched ceiling. A small ball marked m "
       "moves toward it from the left, with an open arrow to the right marked v above it and an arrow with a hollow "
       "head below it marked m v. A thin arrow, marked positive, points to the right. (b) The ball is now in the left "
       "side of the block, and the string still hangs straight down. A short open arrow to the right of the block is "
       "marked v prime. Below the block an arrow with a hollow head, marked open bracket m + M close bracket v prime, "
       "has the same length as the arrow m v in (a). (c) The block and its string have swung up to the right, and a "
       "dashed outline shows the block at its lowest place. The string is marked L. A thin straight line marked c "
       "joins the middles of the two blocks, and a double arrow on the right, marked h, spans the height between "
       "them.")


def ceiling(c, x):
    ph.ceiling(c, x - 0.3, x + 0.3, 0.0)


def hanging(c, x, th=0.0, dashed=False, ball=False):
    """The string from the pivot (x, 0) and the block turned with it by th degrees; gives back the middle."""
    t = math.radians(th)
    d = np.array([math.sin(t), -math.cos(t)])          # down the string
    s = np.array([-d[1], d[0]])                        # across it
    pivot = np.array([x, 0.0])
    mid = pivot + L * d
    top = mid - (BH / 2) * d
    corners = [mid + sx * (BW / 2) * s + sy * (BH / 2) * d for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    pts = [tuple(p) for p in corners]
    if dashed:
        c.path([tuple(pivot), tuple(top)], color="muted", width=style.CTRL, dash="dashed")
        c.path(pts, color="muted", width=style.CTRL, dash="dashed", closed=True)
    else:
        c.path([tuple(pivot), tuple(top)], color="ink", width=style.VECTOR)
        c.path(pts, color="ink", width=style.CURVE, closed=True, fill="muted!25")
    if ball:
        q = mid - (BW / 2 - R - 0.02) * s
        c.circle(tuple(q), R, color="ink", width=style.CTRL, fill="muted!80")
    return mid


def before(a):
    x = 1.35
    ceiling(a, x)
    mid = hanging(a, x)
    a.label(tuple(mid + (0.04, 0.0)), "M", pos="center")
    xb = 0.3
    ph.ball(a, (xb, mid[1]), R)
    a.label((xb - R, mid[1]), "m", pos="left", gap=3)
    yv = mid[1] + 0.22
    open_arrow(a, (xb - 0.1, yv), (xb + 0.45, yv))
    a.label((xb + 0.17, yv + 0.06), "v", pos="above", gap=3)
    yp = mid[1] - 0.3
    mom_arrow(a, (xb - 0.1, yp), (xb - 0.1 + KP, yp))
    a.label((xb - 0.1 + KP / 2, yp - 0.05), "mv", pos="below", gap=3, color="accent")
    positive(a, (0.05, -0.45), 0.45)


def after(b):
    x = 0.45
    ceiling(b, x)
    mid = hanging(b, x, ball=True)
    b.label(tuple(mid + (0.06, 0.0)), "M", pos="center")
    open_arrow(b, (x + BW / 2 + 0.06, mid[1]), (x + BW / 2 + 0.3, mid[1]))
    b.label((x + BW / 2 + 0.18, mid[1] + 0.06), "v'", pos="above", gap=3)
    yp = mid[1] - 0.3
    mom_arrow(b, (x - 0.25, yp), (x - 0.25 + KP, yp))
    b.label((x - 0.25 + KP / 2, yp - 0.05), r"(m+M)\,v'", pos="below", gap=3, color="accent")


def top(c):
    x = 0.4
    ceiling(c, x)
    low = hanging(c, x, dashed=True)
    high = hanging(c, x, TH_DRAW, ball=True)
    t = math.radians(TH_DRAW)
    c.label((x + 0.5 * L * math.sin(t), -0.5 * L * math.cos(t)), "L", pos="above right", gap=2)
    for p in (low, high):
        c.circle(tuple(p), 0.018, color="ink", width=style.CTRL, fill="ink")
    c.path([tuple(low), tuple(high)], color="ink", width=style.CONSTR)
    m = (low + high) / 2
    c.label(tuple(m), "c", pos="below right", gap=3)
    xd = high[0] + BW / 2 + 0.22
    c.path([tuple(high + (0.04, 0.0)), (xd + 0.06, high[1])], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(x + BW / 2 + 0.04, low[1]), (xd + 0.06, low[1])], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (xd, high[1]), (xd, low[1]), "h", offset=0.0)


@figure("s15-07-ballistic", size=(5.2, 1.75), panels=3, ratios=(1.75, 1.15, 1.45), alt=ALT)
def fig(a, b, c):
    a.caption = "before"
    b.caption = "after the hit"
    c.caption = "top of the swing"
    before(a)
    after(b)
    top(c)
