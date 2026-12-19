"""E1, Chapter 12, fig:mxw-b-profile. B in the middle plane of a charging capacitor, in units of mu0 I/(2 pi R),
against r/R: r inside the plates and 1/r outside (_e1_12.b_inside). The dashed curve is 1/r, the field of the wire
at the same distance. The dots are P1 (r = R/2, B = 1/2) and P2 (r = 2R, B = 1/2)."""

from _e1_12 import b_inside

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the magnetic field in the middle plane of a charging capacitor against the distance from the "
       "axis, in units of the radius of the plates. The field rises in a straight line from zero at the axis to 1 at "
       "the edge of the plates, then falls as one over r. A dashed curve, the field of the wire, is above it inside "
       "and joins it outside. Dots mark P1 at half the radius and P2 at twice the radius, both with the field one "
       "half.")


@figure("e1-12-b-profile", size=(WIDE, 2.2), alt=ALT)
def b_profile(c):
    f = ph.Frame(c, (0, 3), (0, 1.5), box=(0, 0, 5.0, 2.6))
    f.axes(r"r/R", r"2\pi R B/(\mu_0 I)", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1, 1.5])
    f.curve(lambda r: 1 / r, 1 / 1.5, 3, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(b_inside, 0, 3, color="accent")
    f.point(0.5, 0.5, r"P_1", pos="below right", color="accent")
    f.point(2.0, 0.5, r"P_2", pos="above right", color="accent")
    c.helper(f(1, 0), f(1, 1))
    c.text(f(1.0, 1.0), "edge of the plates", pos="above right", color="mutedtext")
    c.text(f(0.72, 1.45), "wire", pos="right", color="ink")
