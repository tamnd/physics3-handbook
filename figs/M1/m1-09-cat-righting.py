"""M1, Chapter 9, fig:cat-righting (mis:l-needs-turning). A schematic of a falling cat as two halves that turn about
the long axis of the body. The total angular momentum stays zero: the half with its legs in (small I) turns through a
large angle, the half with its legs out (large I) turns a little the other way, and then the roles change."""

import math

from phb.figlib import FULL, figure, style, tint

LONG, SHORT = 0.55, 0.22   # the length of a leg held out and of a leg pulled in

ALT = ("Three panels, each with a cat drawn from the side as two halves, the head at the left. Left: the cat is "
       "upside down, with all four legs up. Middle: the front half has turned over, with short front legs pointing "
       "down, while the back half, with long back legs still up, has turned a little the other way; a large curved "
       "arrow is on the front half and a small one on the back half. Right: the whole cat is upright, with all legs "
       "down; a large curved arrow is on the back half and a small one on the front half. Each panel says L = 0.")


def ellipse(cx, cy, rx, ry, a0=0.0, a1=360.0, n=60):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def cat(c, front, back, lf, lb, turn_front=0, turn_back=0):
    """front, back: +1 when the legs of that half point up, -1 when down. lf, lb: the leg lengths.
    turn_front, turn_back: 0, or the size of a curved arrow about the long axis (+ large, - small reverse)."""
    for x, s, n in ((-0.75, front, lf), (-0.40, front, lf), (0.40, back, lb), (0.75, back, lb)):
        c.segment((x, s * 0.22), (x, s * (0.26 + n)), color="ink", width=2.4)
    c.path(ellipse(-0.50, 0.0, 0.62, 0.30), color="ink", width=style.VECTOR, closed=True,
           fill=tint("accent", 0.75))
    c.path(ellipse(0.50, 0.0, 0.62, 0.30), color="ink", width=style.VECTOR, closed=True, fill=tint("muted", 0.75))
    # the head, with ears on the side of the front legs' back (up when the front is upright)
    h = (-1.32, 0.0)
    e = -front
    c.circle(h, 0.24, color="ink", width=style.VECTOR, fill=tint("accent", 0.75))
    for dx in (-0.12, 0.10):
        c.polygon([(h[0] + dx - 0.07, h[1] + e * 0.19), (h[0] + dx + 0.07, h[1] + e * 0.19),
                   (h[0] + dx, h[1] + e * 0.38)], color="ink", width=style.CTRL, fill=tint("accent", 0.75))
    # the tail, on the side of the back half's back
    t = -back
    c.path([(1.10, 0.0), (1.45, t * 0.15), (1.65, t * 0.45)], color="ink", width=2.0, smooth=True)
    for x0, size in ((-0.575, turn_front), (0.575, turn_back)):
        if size > 0:                         # a large turn about the long axis
            c.path(ellipse(x0, 0.0, 0.10, 0.50, -60, 250), color="accent", width=style.CURVE, arrow="->")
        elif size < 0:                       # a small turn the other way
            c.path(ellipse(x0, 0.0, 0.10, 0.50, 150, 60), color="accent", width=style.CURVE, arrow="->")
    c.label((0.0, -1.15), "L = 0", pos="center")
    c.view(-1.7, 1.8, -1.3, 1.0)            # the same frame in each panel


@figure("m1-09-cat-righting", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def cat_righting(a, b, c):
    cat(a, 1, 1, LONG, LONG)
    a.caption = "upside down"
    cat(b, -1, 1, SHORT, LONG, turn_front=1, turn_back=-1)
    b.caption = "the front half turns"
    cat(c, -1, -1, LONG, SHORT, turn_front=-1, turn_back=1)
    c.caption = "the back half turns"
