"""S15, Chapter 8, fig:cmo-plumb-setup (lab:cmo-plumb, sec:cmo-plumb-lab). The set-up of the card lab, not to scale.
(a) Seen from the front: the card L (_s15_08c, the L of ex:cmo-l-shape with the paper square on its back, dashed)
hangs from the pin through hole 2, turned until its centre of mass (with the square) is straight under the pin. The
pin sits in the end of a cork on the table. The thread hangs from the same pin with a nut below the card; two dots
under the thread, and the line from hole 1, already drawn. (b) Seen from the side: the table, the cork taped on it
with one end past the edge, the pin level in that end, the card edge-on a little out from the cork, and the thread
in front of the card with its nut. The thicknesses and gaps of (b) are drawn larger than they are.
"""

import math

from _s15_08c import G1, HOLES, OUTLINE, PATCH_POLY, paper_segments

import numpy as np

from phb.figlib import figure, style

ALT = ("Two parts, not to scale. (a) Seen from the front: the end of a cork, a circle, sits on the top edge of a "
       "table. A pin through its middle holds an L shape of card by a hole near the end of one arm, so the card "
       "hangs turned, with the gap between its arms on the left. A dashed square on the card marks paper across "
       "the gap. A thin line runs from hole 1, at the top of the other arm, across the card and the square. A "
       "thread hangs straight down from the pin, past the card, to a small nut below it, with two dots on the card "
       "under the thread. Hole 3 is marked near the outer corner. (b) Seen from the side: a cork lies on the table "
       "with one end past the edge. A pin sticks out level from that end. The card hangs edge-on from the pin, a "
       "little out from the cork, and the thread with its nut hangs just in front of the card.")

R_CORK = 1.2                                     # cm, the radius of the cork
PIN = np.array(HOLES[2])
_v = np.array(G1) - PIN
_t = -math.pi / 2 - math.atan2(_v[1], _v[0])
ROT = np.array([[math.cos(_t), -math.sin(_t)], [math.sin(_t), math.cos(_t)]])


def turn(p):
    """A point of the flat card, in the frame of the hanging card: the pin at the origin, y up."""
    return tuple(ROT @ (np.asarray(p, float) - PIN))


CARD = [turn(p) for p in OUTLINE]
LOW = min(p[1] for p in CARD)                    # the lowest point of the card
NUT_Y = LOW - 2.5
assert abs(turn(G1)[0]) < 1e-9 and turn(G1)[1] < 0


def nut_front(c, x, y, s=0.75):
    pts = [(x + s * math.cos(math.radians(30 + 60 * k)), y + s * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
    c.polygon(pts, fill="muted", color="ink", width=style.CTRL)
    c.circle((x, y), 0.3 * s, color="ink", width=style.CONSTR, fill="white")


@figure("s15-08-plumb-setup", size=(4.6, 3.0), panels=2, ratios=(1.35, 1.0), alt=ALT)
def plumb_setup(a, b):
    a.caption = "from the front"
    b.caption = "from the side"
    # (a) the table front, the card, the square on its back, the line from hole 1
    top = -R_CORK
    a.polygon([(-15.0, top), (11.0, top), (11.0, top - 3.0), (-15.0, top - 3.0)], fill="light", color="muted",
              width=style.CTRL)
    a.text((8.5, top - 1.5), "table", pos="center")
    a.polygon(CARD, fill="white", color="ink", width=style.VECTOR)
    a.polygon([turn(p) for p in PATCH_POLY], color="muted", width=style.CTRL, dash="dashed")
    h1 = np.array(HOLES[1])
    u1 = (np.array(G1) - h1) / np.linalg.norm(np.array(G1) - h1)
    for p, q in paper_segments(HOLES[1], tuple(u1), [OUTLINE, PATCH_POLY]):
        a.segment(turn(p), turn(q), color="muted", width=style.CTRL)
    for k in (1, 3):
        a.point(turn(HOLES[k]), hollow=True, r=1.6)
    a.text(turn(HOLES[1]), "1", pos="below right", gap=3)
    a.text(turn(HOLES[3]), "3", pos="left", gap=3)
    # the cork end and the pin
    a.circle((0.0, 0.0), R_CORK, color="ink", width=style.CTRL, fill="light")
    a.text((-R_CORK, 0.6), "cork", pos="above left")
    # the thread, its nut, and the two dots under it
    a.segment((0.0, 0.0), (0.0, NUT_Y + 0.75), color="ink", width=style.CTRL)
    nut_front(a, 0.0, NUT_Y)
    a.text((0.9, NUT_Y), "nut", pos="right")
    segs = paper_segments(HOLES[2], tuple(_v / np.linalg.norm(_v)), [OUTLINE, PATCH_POLY])
    far = segs[-1][1]
    for p in (turn(segs[0][0]), turn(far)):
        y = top - 4.5 if p[1] > top else p[1] + 1.2
        a.point((0.0, y), r=1.3)
    a.point((0.0, 0.0), r=1.6)
    a.text((R_CORK + 0.7, 0.2), "pin", pos="right")
    a.text((0.4, (turn(far)[1] + NUT_Y) / 2), "thread", pos="right")
    # (b) seen from the side: the table edge at x = 0, the cork, the pin, the card edge-on, the thread
    b.polygon([(-7.0, top), (0.0, top), (0.0, top - 3.0), (-7.0, top - 3.0)], fill="light", color="muted",
              width=style.CTRL)
    b.text((-3.5, top - 1.5), "table", pos="center")
    b.polygon([(-1.5, -R_CORK), (3.0, -R_CORK), (3.0, R_CORK), (-1.5, R_CORK)], fill="light", color="ink",
              width=style.CTRL)
    b.text((0.75, R_CORK), "cork", pos="above")
    b.segment((2.0, 0.0), (5.2, 0.0), color="ink", width=style.VECTOR)
    b.circle((5.3, 0.0), 0.18, color="ink", width=style.CTRL, fill="ink")
    b.text((5.4, 0.2), "pin", pos="above right")
    xc, xt = 3.7, 4.5
    b.polygon([(xc - 0.12, 0.9), (xc + 0.12, 0.9), (xc + 0.12, LOW), (xc - 0.12, LOW)], fill="white", color="ink",
              width=style.CTRL)
    b.text((xc - 0.2, LOW + 6.0), "card", pos="left")
    b.segment((xt, 0.0), (xt, NUT_Y + 0.35), color="ink", width=style.CTRL)
    b.polygon([(xt - 0.6, NUT_Y - 0.35), (xt + 0.6, NUT_Y - 0.35), (xt + 0.6, NUT_Y + 0.35), (xt - 0.6, NUT_Y + 0.35)],
              fill="muted", color="ink", width=style.CTRL)
    b.text((xt + 0.7, NUT_Y), "nut", pos="right")
    b.text((xt + 0.2, LOW + 4.0), "thread", pos="right")
