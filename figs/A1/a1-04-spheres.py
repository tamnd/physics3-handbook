"""A1, Chapter 4, fig:tel-spheres. The light of a point source S through two spheres about it, of radius r and 2r.

The same cone of light from S that crosses an area A of the sphere of radius r crosses an area 4A of the sphere of
radius 2r, since the sides of the patch double. The power through the two patches is the same, so the flux at 2r is
a quarter of that at r. On the left a side view, with the two spheres as arcs; on the right the two patches seen face
on, the larger made of four squares, each the size of the smaller.
"""

import math

from phb.figlib import HALF, WIDE, figure, style, tint  # noqa: F401
from phb.figlib import physics as ph

R = 1.0                       # the radius of the inner sphere, in the units of the drawing
HALF_ANG = 13.0               # degrees, the half angle of the cone
S = (0.0, 0.0)
H1 = R * math.sin(math.radians(HALF_ANG))      # half the side of the patch at r
assert abs(2 * (2 * H1) - 2 * (2 * R * math.sin(math.radians(HALF_ANG)))) < 1e-12
assert (2 * 2 * H1) ** 2 == 4 * (2 * H1) ** 2   # twice the side, four times the area

ALT = ("On the left, a side view: a point source S sends out a narrow cone of light to the right. Two arcs of "
       "spheres about S, of radius r and 2r, cross the cone. The cone crosses a patch of area A on the inner sphere "
       "and a patch twice as tall on the outer sphere. On the right, the two patches face on: a small square of area "
       "A, and a square twice as wide made of four such squares, with area 4A.")


@figure("a1-04-spheres", size=(WIDE, 2.4), alt=ALT)
def spheres(c):
    a = math.radians(HALF_ANG)
    fill = tint("accent", 0.85)
    c.region([S, (2.35 * R * math.cos(a), 2.35 * R * math.sin(a)), (2.35 * R * math.cos(a), -2.35 * R * math.sin(a))],
             color="accent")
    for s in (1, -1):
        c.segment(S, (2.35 * R * math.cos(a), s * 2.35 * R * math.sin(a)), color="accent", width=style.VECTOR)
    for rr in (R, 2 * R):
        c.arc(S, rr, -38, 38, color="muted", width=style.CONSTR)
        c.arc(S, rr, -HALF_ANG, HALF_ANG, color="ink", width=1.6)
    c.point(S, color="ink", r=2.2)
    c.label(S, "S", pos="left", gap=3)
    c.label((R * math.cos(a), R * math.sin(a)), "A", pos="above left", gap=2)
    c.label((2 * R * math.cos(a), 2 * R * math.sin(a)), "4A", pos="above left", gap=2)
    # the two radii, below the cone
    y = -0.95
    ph.dimension(c, (0.0, y), (R, y), "r", ext=False)
    ph.dimension(c, (0.0, y - 0.3), (2 * R, y - 0.3), "2r", ext=False)
    # the patches face on
    x0, y0 = 3.0, -0.2 * R
    s1 = 2 * H1 * 1.6                     # the face-on side at the scale of the inset
    c.polygon([(x0, y0), (x0 + s1, y0), (x0 + s1, y0 + s1), (x0, y0 + s1)], fill=fill, color="ink")
    c.label((x0 + s1 / 2, y0), "A", pos="below", gap=3)
    x1 = x0 + s1 + 0.45
    for i in range(2):
        for j in range(2):
            p = (x1 + i * s1, y0 - s1 / 2 + j * s1)
            c.polygon([p, (p[0] + s1, p[1]), (p[0] + s1, p[1] + s1), (p[0], p[1] + s1)], fill=fill, color="ink")
    c.label((x1 + s1, y0 - s1 / 2), "4A", pos="below", gap=3)
