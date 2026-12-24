"""R1, Chapter 1, fig:gal-frames. The two frames of the chapter: S, and S' moving along the x axis of S at v. At the
time t the origin O' lies at vt in S; an event at x in S lies at x' = x - vt in S'. Drawn with vt = 2.0 and x = 3.4,
so x' = 1.4.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

VT, X = 2.0, 3.4
XP = X - VT
assert abs(XP - 1.4) < 1e-12

ALT = ("Two sets of axes. The frame S has its origin O on the left, with axes x and y. The frame S prime has its "
       "origin O prime a distance v t further to the right, with axes x prime and y prime, and an arrow v shows that "
       "it moves to the right. A dot marks an event on the x axis. Marked lengths show x from O to the event, v t "
       "from O to O prime, and x prime from O prime to the event.")


@figure("r1-01-frames", size=(0.8 * WIDE, 1.7), alt=ALT)
def frames(c):
    c.path([(0, 0), (4.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, 1.5)], color="ink", width=style.AXIS, arrow="->")
    c.label((4.6, 0), "x", pos="right")
    c.label((0, 1.5), "y", pos="above")
    c.label((0, 0), "O", pos="below left")
    c.path([(VT, 0), (VT, 1.5)], color="accent", width=style.AXIS, arrow="->")
    c.path([(VT, 0.0), (4.6, 0.0)], color="accent", width=style.AXIS)
    c.label((VT, 1.5), "y'", pos="above", color="accent")
    c.label((4.6, 0.0), "x'", pos="above right", color="accent")
    c.label((VT, 0), "O'", pos="below left", color="accent")
    c.arrow((VT + 0.15, 1.1), (VT + 0.95, 1.1), color="accent", width=1.1)
    c.label((VT + 0.55, 1.1), "v", pos="above", color="accent")
    c.point((X, 0), r=2.4)
    c.text((X + 0.1, 0.12), "event", pos="above right")
    ph.dimension(c, (0, 0), (X, 0), "x", offset=-0.75)
    ph.dimension(c, (0, 0), (VT, 0), "vt", offset=-0.4)
    ph.dimension(c, (VT, 0), (X, 0), "x'", offset=0.45, color="accent")
