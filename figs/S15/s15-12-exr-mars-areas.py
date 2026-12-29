"""S15, Chapter 12, fig:amo-exr-mars-areas (exr:amo-mars-areas). The orbit of Mars to scale, an ellipse with the
nearest point 207 and the furthest point 249 million km from the Sun (eccentricity 0.092), the Sun at its focus
(MA_* of _s15_12c.py). Two thin triangles with their tip at the Sun and their base along the velocity, centred on
the nearest and on the furthest point. The bases are the distances that Mars covers in the same time, drawn for
MA_FIG_DAYS = 40 days so that the triangles show (the problem uses one day). Their areas are equal. The velocities
v1 and v2 at the two points, in the ratio r2/r1, and the distances r1 and r2.
"""

import math

from _s15_12c import DAY, MA_E, MA_FIG_DAYS, MA_R1, MA_R2, MA_V1, MA_V2

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 1.0 / (0.5 * (MA_R1 + MA_R2))          # units of the drawing per metre: the half long axis is 1
A = 1.0
B = A * math.sqrt(1 - MA_E ** 2)
C = A * MA_E                                # the Sun at (0, 0), the centre of the ellipse at (-C, 0)
R1, R2 = MA_R1 * K, MA_R2 * K
H1 = MA_V1 * MA_FIG_DAYS * DAY * K          # the bases of the triangles
H2 = MA_V2 * MA_FIG_DAYS * DAY * K
VS = 0.022                                  # units of the drawing per km/s for the arrows of the velocity
assert abs(R1 - (A - C)) < 1e-12 and abs(R2 - (A + C)) < 1e-12
assert abs(0.5 * R1 * H1 - 0.5 * R2 * H2) < 1e-9 and 0.3 < H1 < 0.5 and H2 < H1

ALT = ("An ellipse that is almost a circle, with a filled circle marked Sun a little to the right of its centre. Two "
       "thin shaded triangles have their tips at the Sun. The right triangle is short and wide, with its base across "
       "the nearest point of the orbit; the left triangle is long and narrow, with its base across the furthest point. "
       "They have the same area. At the nearest point, an arrow marked v1 points up; at the furthest point, a shorter "
       "arrow marked v2 points down. The distances from the Sun are marked r1 and r2.")


@figure("s15-12-exr-mars-areas", size=(3.6, 2.6), alt=ALT)
def mars_areas(c):
    orbit = [(-C + A * math.cos(2 * math.pi * i / 240), B * math.sin(2 * math.pi * i / 240)) for i in range(240)]
    c.path([(0.0, 0.0), (R1, -H1 / 2), (R1, H1 / 2)], color="accent", width=style.CONSTR, closed=True,
           fill="accent!30")
    c.path([(0.0, 0.0), (-R2, H2 / 2), (-R2, -H2 / 2)], color="accent", width=style.CONSTR, closed=True,
           fill="accent!30")
    c.path(orbit, color="ink", width=style.CURVE, closed=True, smooth=True)
    c.circle((0.0, 0.0), 0.06, color="ink", width=style.CTRL, fill="accent")
    c.text((0.0, 0.07), "Sun", pos="above", gap=1)
    p1, p2 = (R1, 0.0), (-R2, 0.0)
    c.point(p1, r=1.6)
    c.point(p2, r=1.6)
    ph.force(c, p1, (0.0, VS * MA_V1 / 1e3), label="v_1")
    ph.force(c, p2, (0.0, -VS * MA_V2 / 1e3), label="v_2")
    ph.dimension(c, (0.0, 0.0), p1, "r_1", offset=-(B + 0.2))
    ph.dimension(c, p2, (0.0, 0.0), "r_2", offset=-(B + 0.2))
