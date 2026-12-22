"""E3, Chapter 1, fig:lit-exr-shadow (exr:lit-penumbra). The edge of a flat roof 4.0 m above a floor, with the Sun high.

The rays from the two sides of the Sun's disc that graze the edge bound a band of penumbra on the floor, 37 mm wide. The
angle is drawn much larger than the Sun's 9.3 mrad; the exercise asks for that angle and for the ratio of the Sun's
distance to its size.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, W = 4.0, 37e-3
assert round(W / H * 1e3, 2) == 9.25 and round(H / W) == 108

ALT = ("A flat roof sticks out from the left and ends at an edge, 4.0 metres above a floor. Two lines from the edge go "
       "down to the floor, a little apart: the rays from the two sides of the Sun that graze the edge. Between their "
       "feet the floor has a band of half-shadow marked 37 millimetres. To the left of the band the floor is in full "
       "shadow, and to the right it is in full sunlight.")


@figure("e3-01-exr-shadow", size=(FULL * 0.7, 2.0), alt=ALT)
def shadow(c):
    c.view(-2.6, 2.8, -0.75, 3.0)
    ph.ground(c, -2.4, 2.4, 0.0)
    c.polygon([(-2.4, 2.4), (0.0, 2.4), (0.0, 2.6), (-2.4, 2.6)], fill="light", color="ink", width=style.VECTOR)
    c.segment((0.0, 2.4), (-0.35, 0.0), color="accent", width=style.CONSTR)
    c.segment((0.0, 2.4), (0.35, 0.0), color="accent", width=style.CONSTR)
    c.region([(0.0, 2.4), (-0.35, 0.0), (0.35, 0.0)], color="muted", k=0.8)
    c.brace((0.35, -0.05), (-0.35, -0.05), r"37\ \mathrm{mm}")
    ph.dimension(c, (0.8, 2.4), (0.8, 0.0), r"4.0\ \mathrm{m}")
    c.text((-1.3, 2.6), "roof", pos="above")
    c.text((-1.4, 0.0), "shadow", pos="above")
    c.text((1.05, 0.0), "sunlight", pos="above right")
