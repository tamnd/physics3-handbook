"""F7, Chapter 2, fig:nas-equant, Section 1. An equant: a circle with centre C, the Earth (for Ptolemy) or the Sun
(for Kepler) at the distance e on one side of C, and the equant Q at the same distance on the other side. The
planet P is where the line from Q, turned by the angle M, meets the circle. A sketch: e is drawn as 0.25 of the
radius, larger than for any planet, and M as 60 degrees."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

E = 0.25
M = math.radians(60)
Q, S = (E, 0.0), (-E, 0.0)
# P = Q + s (cos M, sin M) on the unit circle
_b = E * math.cos(M)
_s = -_b + math.sqrt(_b * _b - (E * E - 1))
P = (E + _s * math.cos(M), _s * math.sin(M))
assert abs(math.hypot(*P) - 1) < 1e-12

ALT = ("A circle with its centre marked C. On a horizontal line through C, a point marked Earth or Sun lies to the "
       "left of C and a point marked Q lies to the right of C at the same distance, each distance marked e. A point "
       "P on the circle is joined to Q by a line, and the angle at Q between the horizontal line and QP is marked "
       "M. A dashed line joins P to the point on the left.")


@figure("f7-02-equant", size=(3.0, 2.5), alt=ALT)
def equant(c):
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.segment((-1.0, 0), (1.0, 0), color="muted", width=0.4)
    c.segment(Q, P, color="accent", width=1.0)
    c.segment(S, P, color="ink", width=0.6, dash="dashed")
    c.angle(Q, (1.0, 0), P, "M", r=14)
    c.point((0, 0), "C", pos="above")
    c.point(Q, "Q", pos="below right")
    c.point(S, color="ink", r=2.0)
    c.text(S, "Earth or Sun", pos="above left", gap=3)
    c.point(P, "P", pos="above right")
    ph.dimension(c, (-E, -0.14), (0, -0.14), "e")
    ph.dimension(c, (0, -0.14), (E, -0.14), "e")
