"""B1, Chapter 1, fig:kck-lab-setup. The set-up of the lab seen from above, to scale in metres: the thrower at the
origin throws along the x axis; the ball lands about 5 m away; a phone on a tripod stands 5 m from the plane of the
throw, at its middle, and films at right angles to it; a metre stick lies in the plane of the throw as the scale.
The two lines from the phone are the edges of a view 70 degrees wide, a typical value for the main camera of a
phone. The assert checks that the view covers the whole throw."""

import math

from phb.figlib import figure

PHONE, DIST, HALF = (2.5, -5.0), 5.0, math.radians(35)
EDGE = DIST * math.tan(HALF)
assert PHONE[0] - EDGE < -0.5 and PHONE[0] + EDGE > 5.5, EDGE

ALT = ("A plan of the lab from above, with a scale in metres. The thrower stands at the left end of a line along "
       "which the ball flies, and the ball lands about 5 metres away. A metre stick lies on that line near its "
       "middle. A phone on a tripod stands 5 metres in front of the middle of the line and points at it. Two lines "
       "from the phone show the edges of its view, which take in the whole line from the thrower to the landing "
       "point.")


@figure("b1-01-lab-setup", size=(3.4, 2.8), alt=ALT)
def lab_setup(c):
    for s in (-1, 1):
        c.segment(PHONE, (PHONE[0] + s * EDGE * 1.05, 0.25), color="muted", width=0.6, dash="dashed")
    c.arrow((0.0, 0.0), (5.0, 0.0), color="series1", width=1.2)
    c.point((0.0, 0.0), color="series2", r=3.0)
    c.text((0.0, 0.0), "thrower", pos="above")
    c.text((5.0, 0.0), "landing", pos="above")
    c.segment((2.0, -0.18), (3.0, -0.18), color="ink", width=2.0)
    c.text((2.5, -0.18), "metre stick", pos="below")
    c.region([(PHONE[0] - 0.25, PHONE[1] - 0.12), (PHONE[0] + 0.25, PHONE[1] - 0.12),
              (PHONE[0] + 0.25, PHONE[1] + 0.12), (PHONE[0] - 0.25, PHONE[1] + 0.12)], color="ink")
    c.text(PHONE, "phone on tripod", pos="below")
    c.arrow((3.5, PHONE[1] + 0.15), (3.5, -0.05), both=True, color="ink", label=r"5\ \mathrm{m}", pos="right", at=0.5)
    c.view(-1.4, 6.9, -6.0, 0.8)
