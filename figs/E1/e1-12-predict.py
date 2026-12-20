"""E1, Chapter 12, fig:mxw-predict. A capacitor with round plates of radius R, seen from the side, charged by a
current I in a long straight wire along the axis. P1 is in the middle plane of the gap at R/2 from the axis, P2 in
the same plane at 2R, and P3 beside the wire at 2R from it, far from the capacitor."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A side view of a capacitor: two vertical plates of half height R with a narrow gap, and a horizontal wire "
       "that enters the left plate and leaves the right plate, with the current I. Three points are marked: P1 in "
       "the gap at half the radius above the axis, P2 in the plane of the gap at twice the radius above the axis, "
       "and P3 above the wire, far to the left of the capacitor, also at twice the radius.")

R = 1.0
XL, XR = 3.9, 4.7
XM = 0.5 * (XL + XR)


@figure("e1-12-predict", size=(WIDE, 2.2), alt=ALT)
def predict(c):
    c.view(-0.3, 6.6, -1.3, 2.4)
    ph.wire(c, [(0, 0), (XL, 0)])
    ph.wire(c, [(XR, 0), (6.4, 0)])
    for x, col in ((XL, "accent"), (XR, "ink")):
        c.segment((x, -R), (x, R), color=col, width=2.2)
    c.label((XL, R), "+", pos="above left", color="accent")
    c.label((XR, R), "-", pos="above right")
    ph.current(c, (0.2, 0), (1.4, 0), label="I", side=-1, length=0.5)
    ph.current(c, (5.0, 0), (6.2, 0), label="I", side=-1, length=0.5)
    c.helper((XM, 0), (XM, 2 * R))
    c.helper((1.4, 0), (1.4, 2 * R))
    c.point((XM, R / 2), "P_1", pos="right")
    c.point((XM, 2 * R), "P_2", pos="right")
    c.point((1.4, 2 * R), "P_3", pos="right")
    ph.dimension(c, (XL - 0.55, 0), (XL - 0.55, R), r"R", offset=0.0)
    ph.dimension(c, (1.15, 0), (1.15, 2 * R), r"2R", offset=0.0)
    ph.dimension(c, (XR + 0.7, 0), (XR + 0.7, 2 * R), r"2R", offset=0.0)
