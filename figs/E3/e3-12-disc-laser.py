"""E3, Chapter 12, fig:grt-disc-laser. Measuring the track spacing of a DVD with a pointer and a card, to scale.

A side view in millimetres, x across the page (the axis of the beam) and y up, drawn to one scale in both directions.
The card of A4, 297 mm long, stands upright at x = 0 with its long side along y from -148.5 to 148.5 mm, and a hole
5 mm wide in its middle on the axis y = 0. The pointer, a body 100 mm long and 14 mm thick, lies on the axis behind
the card, from x = -112 to -12 mm. The DVD, 120 mm across and 1.2 mm thick, with its centre hole 15 mm across,
stands parallel to the card at L = 75 mm (its shiny face at x = 75 mm); its centre lies 40 mm above the axis, so the
beam meets it at the radius 40 mm.

The beam runs along the axis, square onto the disc. The orders 1 and -1 leave the disc at THETA = 61.3 degrees from
its normal (the axis), up and down, and reach the card at y = +-X with X = L tan(THETA) = 137 mm (asserted), inside
its half-length 148.5 mm (asserted), so the two spots lie 2X = 274 mm apart, near the ends of the card. The order 0
goes back along the axis into the hole. THETA is the angle of ex:grt-dvd-pitch (tan THETA = 137/75); with the pointer
at 650 nm it gives d = 650/sin(THETA) = 741 nm.
"""

import math

from _e3_12b import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

L, THETA = 75.0, 61.3
X = L * math.tan(math.radians(THETA))
HALF = 297.0 / 2
assert round(X) == 137 and round(2 * X) == 274 and X < HALF
assert round(math.degrees(math.atan(137 / 75)), 1) == THETA and round(650 / (137 / math.hypot(137, 75))) == 741
YC, R, RH, T = 40.0, 60.0, 7.5, 1.2          # the centre, radius, radius of the hole and thickness of the disc
HOLE = 2.5

ALT = ("A side view to scale. At the left, a laser pointer lies on a horizontal axis behind an upright card, the "
       "long side of an A4 sheet, 297 millimetres tall, with a small hole in its middle on the axis. The beam goes "
       "through the hole to a DVD, a thin upright bar 120 millimetres long with a gap for its centre hole, standing "
       "parallel to the card 75 millimetres away, its centre above the axis. From the point where the beam meets "
       "the disc two rays, the orders 1 and minus 1, run back to the card at 61.3 degrees from the axis, one up and "
       "one down, and end at two spots near the top and the bottom ends of the card, 274 millimetres apart. The "
       "order 0 goes back along the axis into the hole.")


@figure("e3-12-disc-laser", size=(W(1.0), 3.3), alt=ALT)
def disc_laser(c):
    # the card, with its hole
    for y0, y1 in ((-HALF, -HOLE), (HOLE, HALF)):
        c.polygon([(-1.5, y0), (0, y0), (0, y1), (-1.5, y1)], fill="muted!30", color="ink", width=style.CTRL)
    c.text((-0.75, HALF), "card (A4)", pos="above", gap=2)
    c.segment((-3, -4), (-20, -24), color="ink", width=style.CONSTR)
    c.text((-20, -24), "hole", pos="below left", gap=1)
    # the pointer
    c.rounded_rect(-112, -7, -12, 7, 3, color="ink", width=style.CTRL, fill="muted!35")
    c.polygon([(-12, -4), (-8, -4), (-8, 4), (-12, 4)], color="ink", width=style.CTRL, fill="muted!60")
    c.text((-62, 7), "pointer", pos="above", gap=2)
    # the disc, with its centre hole
    for y0, y1 in ((YC - R, YC - RH), (YC + RH, YC + R)):
        c.polygon([(L, y0), (L + T, y0), (L + T, y1), (L, y1)], fill="ink!70", color="ink", width=style.CTRL)
    c.text((L + T, YC + 0.6 * R), "DVD", pos="right", gap=3)
    # the beam and the order 0
    c.segment((-8, 0), (L, 0), color="accent", width=style.CURVE)
    c.arrow((0, 0), (24, 0), color="accent", width=style.CURVE)
    c.arrow((L, 0), (46, 0), color="accent", width=style.CURVE)
    c.label((48, 0), "m = 0", pos="below", gap=2)
    # the orders 1 and -1, and their spots
    for s in (1, -1):
        ray(c, (L, 0), (0, s * X), at=0.45)
        c.point((0, s * X), r=2.6, color="accent")
    c.label((0.2 * L, 0.8 * X), "m = 1", pos="right", gap=4)
    c.label((0.2 * L, -0.8 * X), "m = -1", pos="right", gap=4)
    c.angle((L, 0), (0, X), (0, 0), label=r"61.3^\circ", r=16)
    # the distances
    xd = -135.0
    for s in (1, -1):
        c.segment((-2, s * X), (xd - 5, s * X), color="muted", width=style.CONSTR)
    ph.dimension(c, (xd, -X), (xd, X), None, color="ink", ext=False)
    c.text((xd, 0), "274 mm", pos="left", gap=3)
    yd = -165.0
    c.segment((0, -HALF - 2), (0, yd - 5), color="muted", width=style.CONSTR)
    c.segment((L, YC - R - 2), (L, yd - 5), color="muted", width=style.CONSTR)
    ph.dimension(c, (0, yd), (L, yd), None, color="ink", ext=False)
    c.label((L / 2, yd), r"L = 75\ \mathrm{mm}", pos="below", gap=3)
