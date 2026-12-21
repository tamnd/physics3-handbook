"""F3, Chapter 5, fig:grd-lab-setup. The stairwell of @lab:grd-stairwell, cut open from the side.

To scale, in metres. The stairwell has a ground floor and five floors above it, 3.00 m apart (18 steps of
0.1667 m, asserted). Each floor has a landing on the left, 1.2 m wide; a flight of 9 steps climbs to a half landing
on the right and a second flight of 9 steps (drawn lighter, it lies behind the first) climbs back to the next landing.
A person stands on the landing of floor 3 with the phone at the height of the chest, 1.3 m above the landing. The
six stops (accent dots) are at that height on each landing, so their heights above the first stop are the heights z
of the landings: 0, 3, 6, 9, 12 and 15 m. A dimension marks one floor, 3.00 m.
"""

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

RISE, N = 0.1667, 18
FLOOR = RISE * N
assert round(FLOOR, 2) == 3.00
LAND, RUN, WIDTH = 1.2, 0.25, 4.0          # m: the landing, the tread of a step, the inside width of the well
CHEST = 1.3                                 # m, the phone above the landing
FLOORS = 6
assert LAND + 9 * RUN < WIDTH - 0.5         # each flight fits between the landing and the half landing

ALT = ("A stairwell cut open from the side, drawn to scale. Six landings on the left, one above the other and 3 "
       "metres apart, are labelled ground floor and floor 1 to floor 5. Between two landings, a flight of nine "
       "steps climbs to the right to a half landing, and a second flight, drawn lighter, climbs back to the "
       "next landing. A person stands on the landing of floor 3 holding a phone at the chest. On each landing a "
       "coloured dot marks the phone at the height of the chest. A dimension on the right marks one floor, 3.00 "
       "metres, which is 18 steps of 0.1667 metres.")


def flight(c, x0, y0, sign, color, width):
    """A flight of 9 steps from (x0, y0), going right (sign = 1) or left (sign = -1)."""
    pts = [(x0, y0)]
    x, y = x0, y0
    for _ in range(9):
        y += RISE
        pts.append((x, y))
        x += sign * RUN
        pts.append((x, y))
    c.path(pts, color=color, width=width)
    return x, y


@figure("f3-05-lab-setup", size=(3.4, 3.6), alt=ALT)
def setup(c):
    top = FLOORS * FLOOR - FLOOR + 1.0
    c.path([(0, -0.3), (0, top + 1.6)], color="ink", width=style.CURVE)
    c.path([(WIDTH, -0.3), (WIDTH, top + 1.6)], color="ink", width=style.CURVE)
    ph.ground(c, -0.3, WIDTH + 0.3, -0.3)
    back = tint("ink", 0.6)
    for k in range(FLOORS):
        y = k * FLOOR
        c.polygon([(0, y - 0.15), (LAND, y - 0.15), (LAND, y), (0, y)], fill=tint("ink", 0.7), width=style.CONSTR)
        name = "ground floor" if k == 0 else f"floor {k}"
        c.text((0, y), name, pos="left", size="footnotesize", gap=3)
        c.point((0.55, y + CHEST), color="accent", r=2.0)
        if k < FLOORS - 1:
            x, yh = flight(c, LAND, y, 1, "ink", style.VECTOR)
            c.polygon([(x, yh - 0.15), (WIDTH, yh - 0.15), (WIDTH, yh), (x, yh)], fill=tint("ink", 0.8),
                      width=style.CONSTR)
            x2, y2 = flight(c, x, yh, -1, back, style.CONSTR)
            assert abs(y2 - (k + 1) * FLOOR) < 1e-9 and abs(x2 - LAND) < 1e-9
    ph.person(c, (0.32, 3 * FLOOR), h=1.75, arm=-15.0)
    ph.dimension(c, (WIDTH, 4 * FLOOR), (WIDTH, 5 * FLOOR), r"3.00\,\mathrm{m}", offset=-0.45)
    c.text((WIDTH + 0.45, 4.5 * FLOOR - 0.7), "18 steps", pos="right", size="footnotesize", gap=3)
    c.text((0.55, 5 * FLOOR + CHEST), "phone", pos="right", color="accent", size="footnotesize", gap=4)
