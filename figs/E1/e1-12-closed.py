"""E1, Chapter 12, fig:mxw-closed. Two surfaces with one edge C close a region, seen edge on: C is the pair of
points (1, 1) and (1, -1), S1 is the flat disc between them (a vertical segment), and S2 is a bag: a tube to x = 2.9
closed by a flat end. (a) A wire carries a steady current through the region: in through S1, out through S2.
(b) The wire ends on the left plate of a capacitor inside the region; the bag closes in the gap, between the plates,
and the right plate is outside. The charge Q of the left plate grows."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels, each with a grey region closed by a flat surface S1 on the left and a bag S2 on the right, which "
       "share the edge C. (a) A wire crosses the region from left to right: the current I enters through S1 and "
       "leaves through S2. (b) The wire enters through S1 and ends on a capacitor plate with the charge Q inside the "
       "region. The end of the bag passes through the gap between the two plates, and the second plate is outside. "
       "Nothing leaves through S2.")

XB = 2.9      # the flat end of the bag
BAG = [(1, 1), (XB, 1), (XB, -1), (1, -1)]


def frame(c):
    c.view(-0.3, 4.2, -1.45, 1.45)
    c.region(BAG, color="muted", k=0.85)
    c.path(BAG, color="mutedtext", width=style.CURVE)
    c.segment((1, 1), (1, -1), color="accent", width=style.CURVE)
    for y in (1, -1):
        c.point((1, y), r=1.8)
    c.label((1, 1), "C", pos="above left")
    c.label((1, -0.55), "S_1", pos="left", color="accent")
    c.label((2.2, 1), "S_2", pos="above", color="mutedtext")


@figure("e1-12-closed", size=(FULL, 2.0), panels=2, alt=ALT)
def closed(a, b):
    frame(a)
    ph.wire(a, [(-0.2, 0), (4.0, 0)])
    ph.current(a, (-0.2, 0), (0.9, 0), label="I", side=1, length=0.45)
    ph.current(a, (2.95, 0), (4.0, 0), label="I", side=1, length=0.45)
    a.caption = "a steady current"

    frame(b)
    xl, xr = 2.6, 3.2
    ph.wire(b, [(-0.2, 0), (xl, 0)])
    ph.wire(b, [(xr, 0), (4.0, 0)])
    b.segment((xl, -0.7), (xl, 0.7), color="accent", width=2.2)
    b.segment((xr, -0.7), (xr, 0.7), color="ink", width=2.2)
    b.label((xl, 0.35), "Q", pos="left", color="accent")
    ph.current(b, (-0.2, 0), (0.9, 0), label="I", side=1, length=0.45)
    b.caption = "a charging capacitor"
