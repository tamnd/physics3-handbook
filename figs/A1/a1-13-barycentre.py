"""A1, Chapter 13, fig:exo-barycentre. The Sun and Jupiter about their centre of mass.

Left: the orbit of Jupiter, a = 5.204 au = 7.785e11 m (the value of ex:exo-sun-k), around the barycentre
(cross), in au. The Sun's circle has the radius a_star = m a / (M + m) = 7.42e8 m (eq:exo-barycentre, the text), 0.0050 au, far too small to
see at this scale. Right: the Sun magnified, in units of its radius 6.957e8 m: its centre circles the cross at
a_star / R_sun = 1.067, so the cross lies just outside its surface. The arrows are the velocities at one moment:
Jupiter 13.06 km/s, the Sun 12.5 m/s, opposite; they are drawn with lengths for clarity, not to scale.

Numbers checked below: a_star = 7.42e8 m; a_star / R_sun from 1.06 to 1.07; the period 11.86 years from Kepler's
third law within 0.1 percent; K = 2 pi a_star / P = 12.5 m/s.
"""

import math

from phb.figlib import WIDE, figure, style, tint

import _a1_13 as s

A_J = 7.785e11 / s.AU                         # the text's 5.204 au
assert abs(A_J - 5.204) < 0.001, A_J
A_SUN = s.M_JUP / (s.M_SUN + s.M_JUP) * A_J * s.AU
assert abs(A_SUN - 7.42e8) < 0.005e8, A_SUN
RATIO = A_SUN / s.R_SUN
assert 1.06 < RATIO < 1.07, RATIO
P_YR = 2 * math.pi * math.sqrt((A_J * s.AU) ** 3 / (s.G * (s.M_SUN + s.M_JUP))) / s.YEAR
assert abs(P_YR - 11.86) < 0.012, P_YR
assert abs(2 * math.pi * A_SUN / (11.86 * s.YEAR) - 12.5) < 0.05

ALT = ("Two drawings. Left: a large circle, the orbit of Jupiter, of radius 5.2 astronomical units, around a cross "
       "at its centre, the centre of mass. Jupiter is a dot on the right of the circle with an arrow pointing up "
       "along the orbit; the Sun sits at the cross, its own circle too small to see. Right: a magnified view of the "
       "centre. The disk of the Sun lies to the left of the cross, which is a little outside the Sun's surface; a "
       "dashed circle through the Sun's centre around the cross is the Sun's path, and an arrow at the Sun's centre "
       "points down, opposite to Jupiter.")


@figure("a1-13-barycentre", size=(WIDE, 2.0), alt=ALT)
def barycentre(c):
    sc = 0.33                                  # drawing units per au, left
    r = A_J * sc
    c.circle((0, 0), r, color="muted", width=style.CONSTR)
    c.point((0, 0), color="ink", r=1.6)
    c.text((0, 0), "Sun", pos="below left", size="footnotesize")
    c.point((r, 0), color="ink", r=2.0)
    c.text((r, 0), "Jupiter", pos="below left", size="footnotesize")
    c.arrow((r, 0), (r, 0.75), color="accent", width=style.VECTOR)
    c.text((0, -r), "5.2 au", pos="below", size="footnotesize")
    c.path([(-0.12, -0.12), (0.12, 0.12)], color="ink", width=style.VECTOR)
    c.path([(-0.12, 0.12), (0.12, -0.12)], color="ink", width=style.VECTOR)
    # right: the Sun magnified, units of its radius times rs
    rs, cx = 0.62, 4.0
    sun = (cx - RATIO * rs, 0.0)
    c.circle((cx, 0), RATIO * rs, color="muted", width=style.CONSTR, dash="dashed")
    c.circle(sun, rs, color="ink", width=style.VECTOR, fill=tint("accent", 0.18))
    c.point(sun, color="ink", r=1.4)
    c.arrow(sun, (sun[0], -0.75), color="accent", width=style.VECTOR)
    c.path([(cx - 0.08, -0.08), (cx + 0.08, 0.08)], color="ink", width=style.VECTOR)
    c.path([(cx - 0.08, 0.08), (cx + 0.08, -0.08)], color="ink", width=style.VECTOR)
    c.path([(cx + 0.12, 0.0), (cx + RATIO * rs + 0.12, 0.0)], color="ink", width=style.CONSTR)
    c.text((cx + RATIO * rs + 0.12, 0.0), "centre of mass", pos="right", size="footnotesize")
    c.text((sun[0], rs), "Sun", pos="above", size="footnotesize")
    c.arrow((cx - 0.1, -0.95), (cx + 0.6, -0.95), color="muted", width=style.CONSTR)
    c.text((cx + 0.6, -0.95), "to Jupiter", pos="right", size="footnotesize")
