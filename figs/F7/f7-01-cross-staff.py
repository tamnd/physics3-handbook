"""F7, Chapter 1, fig:rdp-cross-staff, Section 6 (the cross-staff lab). The cross-staff of the lab seen from above: an
eye behind a sight card with a small hole, a stick with a scale whose zero is x_0 in front of the hole, and a card of
width w across the stick at the reading x. The lines from the hole past the two edges of the card go on to two stars
and make the angle theta at the hole, theta = 2 arctan(w / (2 (x + x_0))) (eq:rdp-cross-staff). A sketch, not to
scale: the stick is drawn narrower than the card, and the angle is opened up."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

HOLE = (0.0, 0.0)
X0 = 0.4            # the zero of the scale, in front of the hole
XC = 2.3            # the card, at the distance x + x_0 from the hole
HW = 0.42           # half the width of the card
SW = 0.15           # half the width of the stick
SH = 0.5            # half the width of the sight card
XS = 4.3            # the stars
DIM = -0.78         # the height of the dimension lines
THETA = 2 * math.degrees(math.atan(HW / XC))
assert HW * (XC + 0.2) / XC < 0.47 and SW < HW

ALT = ("A view from above. An eye at the left looks through a small hole in a sight card that stands across the end "
       "of a stick. The zero of the scale on the stick is a short distance in front of the hole, marked x zero. A "
       "second card stands across the stick at a distance marked x from the zero. Its width across the stick is "
       "marked w. Two straight lines from the hole pass the two edges of the card and go on to two stars at the "
       "right. The angle between the lines at the hole is marked theta.")


@figure("f7-01-cross-staff", size=(4.6, 2.0), alt=ALT)
def cross_staff(c):
    # the stick seen from above, with the tape along its lower side
    c.polygon([(-0.05, -SW), (XS - 0.6, -SW), (XS - 0.6, SW), (-0.05, SW)], fill="white", color="ink", width=0.6)
    k = 0
    while X0 + 0.1 * k < XS - 0.65:
        c.tick((X0 + 0.1 * k, -SW), (0, 1), length=3.0 if k % 5 == 0 else 1.5)
        k += 1
    # the sight card across the stick, with the hole on the line of sight
    c.segment((0, -SH), (0, -0.04), color="ink", width=1.6)
    c.segment((0, 0.04), (0, SH), color="ink", width=1.6)
    # the eye behind it
    c.circle((-0.32, 0), 0.17, color="ink", width=0.7, fill="white")
    c.point((-0.16, 0), color="ink", r=1.6)
    # the card across the stick
    c.segment((XC, -HW), (XC, HW), color="accent", width=2.2)
    # the lines of sight to the two stars
    for s in (1, -1):
        end = (XS, s * HW * XS / XC)
        c.segment(HOLE, end, color="ink", width=0.5)
        c.point(end, color="ink", r=2.4)
    c.angle(HOLE, (XC, -HW), (XC, HW), r"\theta", r=34)
    # the lengths
    ph.dimension(c, (0, DIM), (X0, DIM), "x_0")
    ph.dimension(c, (X0, DIM), (XC, DIM), "x")
    ph.dimension(c, (XC + 0.2, -HW), (XC + 0.2, HW), "w")
    c.helper((0, -SH - 0.03), (0, DIM - 0.06))
    c.helper((X0, -SW), (X0, DIM - 0.06))
    c.helper((XC, -HW - 0.03), (XC, DIM - 0.06))
    c.view(-0.6, XS + 0.3, -1.05, 0.95)
