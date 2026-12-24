"""B1, Chapter 10, fig:col-lab-setup, Section 6 (the lab). The first part of the lab seen from above, to scale in
cm: light comes up the page through a slot 8 cm wide in a card along y = 0 and falls on a round glass of water of
radius 3.5 cm whose centre is d = 12 cm from the card. The rainbow ray of red light (700 nm, n from _b1_10.n_water,
b = sin theta_i from _b1_10.bow) enters near one side of the glass, is reflected once at the back and comes down to
the card on the other side of the slot, at 42.4 degrees from the direction back toward the light. It meets the card
at s = d tan(42.4) + s_0 = 15.06 cm with s_0 = 4.09 cm. The matching ray on the other side is drawn thin."""

import math

from phb.figlib import figure, tint

from _b1_10 import bow, drop_path, n_water

ALT = ("A view from above. A horizontal line across the bottom is the card, with a gap in the middle labelled "
       "slot. Arrows labelled light come up from below through the slot. Above the slot, 12 units up, a circle "
       "is labelled glass of water. A vertical double arrow from the card to the centre of the circle is labelled "
       "d. A ray enters the left side of the circle, crosses it, is reflected at the far side and comes back out "
       "on the right side, going down to the right to meet the card well to the right of the slot. A horizontal "
       "double arrow under the card from the middle of the slot to that point is labelled s. The angle at that "
       "point between the ray and the vertical is labelled 42.4°. A thinner ray does the same on the other side, "
       "meeting the card to the left of the slot.")

A, DIST = 3.5, 12.0
NR = n_water(700)
TI, TR, PHI = bow(NR)
B = math.sin(math.radians(TI))
assert round(PHI, 1) == 42.4


def rot(p):
    """Turn the drawing of drop_path (light along +x) to light along +y, with the glass at (0, DIST)."""
    return (-p[1], p[0] + DIST)


def path(flip):
    pts, u = drop_path(B, NR, r=A, flip=flip)
    pts = [rot(p) for p in pts]
    v = (-u[1], u[0])
    t = -pts[2][1] / v[1]
    hit = (pts[2][0] + t * v[0], 0.0)
    return pts, hit


PTS, HIT = path(False)
C = HIT[0] - DIST * math.tan(math.radians(PHI))
assert round(HIT[0], 2) == 15.06 and round(C, 2) == 4.09


@figure("b1-10-lab-setup", size=(5.2, 2.9), alt=ALT)
def lab_setup(c):
    c.segment((-19, 0), (-4, 0), color="ink", width=1.6)
    c.segment((4, 0), (19, 0), color="ink", width=1.6)
    c.text((19, 0), "card", pos="above left")
    c.text((0, 0), "slot", pos="above", halo=True)
    for x in (-2.5, 0.0, 2.5):
        c.arrow((x, -3.6), (x, -0.4), color="accent", width=0.8)
    c.text((2.8, -3.0), "light", pos="right")
    c.circle((0, DIST), A, color="ink", width=1.0, fill=tint("accent", 0.88))
    c.text((0, DIST + A), "glass of water", pos="above")
    for flip, w in ((True, 0.6), (False, 1.1)):
        pts, hit = path(flip)
        c.segment((pts[0][0], -0.4), pts[0], color="accent", width=w)
        c.path(pts, color="accent", width=w)
        c.arrow(pts[2], hit, color="accent", width=w)
    c.path([(-6.5, 0), (-6.5, DIST)], color="ink", width=0.6, arrow="<->")
    c.label((-6.5, DIST / 2), "d", pos="left")
    c.segment((0, DIST), (-6.5, DIST), color="muted", width=0.4, dash="dashed")
    c.path([(0, -1.2), (HIT[0], -1.2)], color="ink", width=0.6, arrow="<->")
    c.label((HIT[0] / 2, -1.2), "s", pos="below")
    c.segment(HIT, (HIT[0], 4.5), color="muted", width=0.5, dash="dashed")
    c.angle(HIT, (HIT[0], 4.5), PTS[2], label=r"42.4^\circ", r=40)
    c.view(-19.5, 19.5, -4.0, 17.0)
