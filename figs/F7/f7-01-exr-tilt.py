"""F7, Chapter 1, fig:exr-rdp-tilt, exercise exr:rdp-card-tilt. The card of the cross-staff seen from above, turned by
a small angle alpha about its middle, at the distance d from the hole. Seen from the hole it fills the width w cos
alpha across the line of sight (Section 6, eq:rdp-cross-staff). A sketch, not to scale: the angle alpha is opened up."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

HOLE = (0.0, 0.0)
DIST = 3.2                 # the drawn distance d
HW = 0.7                   # half the width of the card
ALPHA = math.radians(25)   # the drawn tilt, opened up
EX, EY = HW * math.sin(ALPHA), HW * math.cos(ALPHA)

ALT = ("A view from above. A hole at the left. A straight line from the hole runs to the right along the stick, "
       "to a point at distance d. There a short accent segment for the card crosses the line, turned from the "
       "upright by an angle alpha. Two thin lines join the hole to the ends of the card. A dashed upright "
       "segment shows the card square to the stick. Its full width is marked w, and the upright width that the "
       "turned card fills is marked w cos alpha.")


@figure("f7-01-exr-tilt", size=(4.0, 2.1), alt=ALT)
def tilt(c):
    c.segment(HOLE, (DIST + 0.55, 0), color="muted", width=0.5)
    c.point(HOLE, color="ink", r=2.2)
    a, b = (DIST - EX, -EY), (DIST + EX, EY)
    c.segment((DIST, -HW), (DIST, HW), color="muted", width=0.6, dash="dashed")
    c.segment(a, b, color="accent", width=2.0)
    c.angle((DIST, 0), b, (DIST, HW), r"\alpha", r=30)
    for p in (a, b):
        c.segment(HOLE, p, color="ink", width=0.4)
    ph.dimension(c, (0, -HW - 0.25), (DIST, -HW - 0.25), "d")
    ph.dimension(c, (DIST + 0.55, EY), (DIST + 0.55, -EY), r"w\cos\alpha")
    c.helper(b, (DIST + 0.6, EY))
    c.helper(a, (DIST + 0.6, -EY))
    ph.dimension(c, (DIST - 0.45 - EX, -HW), (DIST - 0.45 - EX, HW))
    c.label((DIST - 0.45 - EX, 0.35), "w", pos=180, color="ink")
    c.view(-0.2, DIST + 1.5, -HW - 0.5, HW + 0.2)
