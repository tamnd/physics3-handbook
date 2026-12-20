"""M1, Chapter 10, fig:plumb-line-cg. A card of irregular shape (a polygon) hangs from a pin, first through A, then
through B. Its centre of gravity G is the centroid of the polygon, computed with the shoelace formula. In each panel
the card is turned about the pin until G is straight below it; the plumb line is the vertical through the pin. In (b)
the line drawn in (a) turns with the card, and the two lines cross at G."""

import math

from _m1_10 import BODY, add, cg_mark, hinge, rot

from phb.figlib import WIDE, figure, style

CARD = [(0.0, 0.0), (1.55, -0.15), (1.85, 0.55), (1.35, 1.05), (1.45, 1.55), (0.55, 1.35), (-0.15, 0.75)]


def centroid(pts):
    """The centroid of a simple polygon (shoelace formula)."""
    a = cx = cy = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        w = x0 * y1 - x1 * y0
        a += w
        cx += (x0 + x1) * w
        cy += (y0 + y1) * w
    return (cx / (3 * a), cy / (3 * a))


G = centroid(CARD)
A = (0.30, 0.98)    # the two holes, inside the card near its edge
B = (1.28, 1.36)


def inside(p, pts):
    """True when the point p is inside the polygon pts (a ray to the right crosses its edges an odd number of times)."""
    n = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        if (y0 > p[1]) != (y1 > p[1]) and p[0] < x0 + (p[1] - y0) * (x1 - x0) / (y1 - y0):
            n += 1
    return n % 2 == 1


assert inside(A, CARD) and inside(B, CARD) and inside(G, CARD)
# check: the centroid of a square is its centre
assert all(abs(u - 0.5) < 1e-12 for u in centroid([(0, 0), (1, 0), (1, 1), (0, 1)]))

ALT = ("Two drawings of the same flat card of irregular shape, with seven corners. (a) The card hangs from a pin "
       "through the point A near its upper left edge. A plumb line hangs from the pin, and a dashed line along it "
       "crosses the card. (b) The card hangs from a pin through a second point B near its upper right edge. "
       "The line from (a) turns with the card, and the new plumb line through B crosses it at the point G, "
       "the centre of gravity.")


def hung(p, hole):
    """The card point p after the card is turned about the hole so that G is straight below the hole, with the
    hole at the origin."""
    d = (G[0] - hole[0], G[1] - hole[1])
    turn = -90.0 - math.degrees(math.atan2(d[1], d[0]))
    return rot((p[0] - hole[0], p[1] - hole[1]), turn)


def panel(c, x0, hole, other, name):
    pts = [add((x0, 0.0), hung(p, hole)) for p in CARD]
    c.polygon(pts, fill=BODY, color="ink", width=style.VECTOR)
    pin = (x0, 0.0)
    g = add(pin, hung(G, hole))
    assert abs(g[0] - x0) < 1e-9 and g[1] < 0        # G is straight below the pin
    # the plumb line: a thread and a small bob
    bob = (x0, min(p[1] for p in pts) - 0.08)    # below the card
    c.segment(pin, bob, color="ink", width=style.CTRL)
    c.polygon([add(bob, (-0.05, 0.0)), add(bob, (0.05, 0.0)), add(bob, (0.0, -0.12))], fill="ink", color="ink",
              width=style.CTRL)
    c.segment(add(pin, (0, -0.02)), g, color="ink", width=style.CTRL, dash="dashed")
    if other is not None:
        q, h = add((x0, 0.0), hung(other, hole)), add((x0, 0.0), hung(G, hole))
        far = add(h, (2.0 * (h[0] - q[0]), 2.0 * (h[1] - q[1])))
        c.segment(q, far, color="mutedtext", width=style.CTRL, dash="dashed")
        cg_mark(c, h, r=0.07)
        c.label(h, "G", pos="below right", gap=5)
        c.point(q, r=1.6, color="mutedtext")
        c.label(q, "A", pos="below", color="mutedtext")
    hinge(c, pin, r=0.05)
    c.label(add(pin, (0.06, 0.27)), name, pos="right")
    c.segment((x0 - 0.3, 0.4), (x0 + 0.3, 0.4), color="ink", width=style.VECTOR)
    c.segment(pin, (x0, 0.4), color="ink", width=style.CTRL)
    return pts + [add(bob, (0.0, -0.12))]


@figure("m1-10-plumb-line-cg", size=(WIDE, 2.6), alt=ALT)
def plumb(c):
    pa = panel(c, 0.0, A, None, "A")
    pb = panel(c, 3.0, B, A, "B")
    ylow = min(p[1] for p in pa + pb) - 0.3
    c.text((0.0, ylow), "(a)", pos="center")
    c.text((3.0, ylow), "(b)", pos="center")
