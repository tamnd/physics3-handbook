"""S14, Chapter 11, fig:drg-exr-descent (exr:drg-descent). A cyclist crouched low (cyclist of _s14_11a.py, turned to
lie along the road) coasts down a straight hill to the right. The hill is drawn steeper than h/L = 0.05 (DS_K of
_s14_11c.py) so that it shows: a right triangle under the road marks the length L = 20 m along the road and the drop
h = 1.0 m. Her velocity is an open arrow above her, along the road. No forces: the problem asks the reader to draw them.
"""

import math

from _s14_02a import open_arrow
from _s14_11a import cyclist
from _s14_11c import DS_K

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert DS_K == 0.05
ANG = 12.0               # degrees, the slope as drawn (steeper than the real hill)
SL = ph.Slope((4.4, 0.0), ANG, 4.6, sign=-1)       # the foot on the right; the road rises to the left


class Turned:
    """Draws on c through a turn by ang degrees about the point o, so that a level drawing lies along the slope."""

    def __init__(self, c, o, ang):
        self.c, self.o = c, o
        self.cs, self.sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))

    def T(self, p):
        x, y = p[0] - self.o[0], p[1] - self.o[1]
        return (self.o[0] + self.cs * x - self.sn * y, self.o[1] + self.sn * x + self.cs * y)

    def path(self, pts, **kw):
        return self.c.path([self.T(p) for p in pts], **kw)

    def circle(self, p, r, **kw):
        return self.c.circle(self.T(p), r, **kw)


ALT = ("A straight road runs down a hill from the upper left to the lower right, with the ground shaded under it. A "
       "cyclist crouches low on a racing bicycle on the road and faces down the hill. An open arrow above her points "
       "down along the road, marked velocity. Under the road, near the foot of the hill, a right triangle has the road "
       "as its long side, marked L = 20 m, and a vertical side marked h = 1.0 m.")


@figure("s14-11-exr-descent", size=(5.0, 2.0), aspect="equal", alt=ALT)
def descent(c):
    top = SL.at(SL.length)
    c.path([SL.foot, tuple(top), (top[0], -0.25), (SL.foot[0] + 0.5, -0.25), (SL.foot[0] + 0.5, 0.0)], color=None,
           closed=True, fill="muted!18")
    c.path([tuple(top), SL.foot, (SL.foot[0] + 0.5, 0.0)], color="ink", width=style.VECTOR)
    o = tuple(SL.at(3.1))
    cyclist(Turned(c, o, -ANG), o, pose="crouched")
    u = SL.u
    p0 = SL.at(3.5, 1.35)
    p1 = p0 - 0.75 * u
    open_arrow(c, tuple(p0), tuple(p1), color="ink", w=0.03, head=0.12)
    c.text(tuple(p1), "velocity", pos="right", gap=4)
    a, b = SL.at(1.6), SL.foot
    corner = (a[0], b[1])
    c.path([tuple(a), corner, tuple(b)], color="ink", width=style.CTRL)
    c.right_angle(corner, tuple(a), tuple(b))
    c.label((a[0], (a[1] + b[1]) / 2), r"h = 1.0\,\mathrm{m}", pos="left", gap=4)
    c.label(tuple(SL.at(0.8, 0.0)), r"L = 20\,\mathrm{m}", pos="above right", gap=5)
