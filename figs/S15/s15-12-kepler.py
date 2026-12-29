"""S15, Chapter 12, fig:amo-kepler (sec:amo-earth, eq:amo-kepler), the still of the moving figure amo-kepler. An
ellipse with the eccentricity 0.5 (the Earth has 0.0167), the Sun at its focus. Two shaded sectors that the planet
sweeps in the same time, a twelfth of the period, one about the nearest point and one about the furthest point
(KEP_SECT of _s15_12b.py, found from Kepler's equation; their areas are equal). The velocity at the nearest point and
at the furthest point, at right angles to the radius, in the ratio r2/r1 = 3 (eq:amo-kepler), and the distances
r1 and r2 from the Sun.
"""

import math

from _s15_12b import KEP_A, KEP_B, KEP_E, KEP_R1, KEP_R2, KEP_SECT, KEP_VRATIO, kepler_pos, poly_area

from phb.figlib import figure, style
from phb.figlib import physics as ph

V1 = 0.9                      # the arrow of the velocity at the nearest point, units of the drawing
V2 = V1 / KEP_VRATIO
assert f"{KEP_VRATIO:.2f}" == "3.00" and abs(poly_area(KEP_SECT[0]) / poly_area(KEP_SECT[1]) - 1) < 1e-3
assert f"{KEP_E:.1f}" == "0.5" and KEP_R1 < KEP_R2 and KEP_B < KEP_A

ALT = ("An ellipse, a little longer than wide, with a filled circle marked Sun inside it, near its right end. Two shaded "
       "wedges run from the Sun to the ellipse: a short, wide wedge round the nearest point on the right, and a long, "
       "thin wedge round the furthest point on the left. They have the same area. At the nearest point, a long arrow "
       "marked v1 points up along the ellipse, and the distance from the Sun is marked r1. At the furthest point, a "
       "short arrow marked v2 points down, and the distance from the Sun is marked r2. An arrow on the ellipse shows "
       "that the planet goes round counterclockwise.")


@figure("s15-12-kepler", size=(4.4, 2.35), alt=ALT)
def kepler(c):
    orbit = [kepler_pos(2 * math.pi * i / 240) for i in range(240)]
    for s in KEP_SECT:
        c.path(s, color="accent", width=style.CONSTR, closed=True, fill="accent!30")
    c.path(orbit, color="ink", width=style.CURVE, closed=True, smooth=True)
    c.circle((0.0, 0.0), 0.11, color="ink", width=style.CTRL, fill="accent")
    c.text((-0.04, 0.11), "Sun", pos="above left", gap=1)     # left, clear of the short wedge
    p1, p2 = kepler_pos(0.0), kepler_pos(math.pi)
    c.point(p1, r=1.6)
    c.point(p2, r=1.6)
    ph.force(c, p1, (0.0, V1), label="v_1")
    ph.force(c, p2, (0.0, -V2), label="v_2")
    ph.dimension(c, (0.0, 0.0), p1, "r_1", offset=-(KEP_B + 0.3))
    ph.dimension(c, p2, (0.0, 0.0), "r_2", offset=-(KEP_B + 0.3))
    q0, q1 = kepler_pos(1.45), kepler_pos(1.6)          # the sense of the motion, on the top of the ellipse
    c.path([q0, q1], color="ink", width=style.VECTOR, arrow="->")
