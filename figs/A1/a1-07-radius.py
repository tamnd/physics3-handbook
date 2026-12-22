"""A1, Chapter 7, fig:str-radius. The radius of the Sun from its angle (eq:str-radius): seen from the Earth at the
distance d, the radius R_sun covers the angular radius s_sun, and R_sun = s_sun d for a small angle. Not to scale; at
1 au the angle is 0.27 degrees.

The program checks the numbers of ex:str-radius: 959.2 arcseconds at 1 au give 6.957e8 m, 109 Earth radii and 9.73
radii of Jupiter, and the angle 0.27 degrees.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_07 import AU, not_to_scale

S = math.radians(959.2 / 3600)
assert round(S * AU / 1e8, 3) == 6.957
assert round(S * AU / 6.3781e6) == 109 and round(S * AU / 7.1492e7, 2) == 9.73
assert round(math.degrees(S), 2) == 0.27

D, R = 8.0, 1.5                   # the distance and the radius in the drawing

ALT = ("A small dot for the Earth on the left and a disk for the Sun on the right, not to scale. A dashed line joins "
       "the Earth to the centre of the Sun, of length d. A second line goes from the Earth to the top of the Sun. The "
       "radius R sun goes straight up from the centre, at a right angle to the dashed line, and the small angle at "
       "the Earth between the two lines is s sun.")


@figure("a1-07-radius", size=(4.25, 1.7), alt=ALT)
def radius(c):
    c.circle((D, 0), R, color="accent", width=style.VECTOR, fill="accent!20")
    e = (0.0, 0.0)
    c.point(e, r"\text{Earth}", pos="left")
    c.path([e, (D, 0)], color="muted", width=style.CTRL, dash="dashed")
    c.path([e, (D, R)], color="ink", width=style.VECTOR)
    c.path([(D, 0), (D, R)], color="accent", width=style.CURVE)
    c.label((D, R / 2), r"R_\odot", pos="right", color="accent")
    c.right_angle((D, 0), (0, 0), (D, R))
    c.angle(e, (D, 0), (D, R), label=r"s_\odot", r=34)
    ph.dimension(c, (0, -1.85), (D, -1.85), label="d")
    c.point((D, 0), color="ink", r=1.4)
    not_to_scale(c, (2.2, 1.3))
