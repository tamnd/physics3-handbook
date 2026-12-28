"""E3, Chapter 12, fig:grt-exr-wall (exercise exr:grt-wall). A green laser, a grating and the spots on a wall.

Seen from above, drawn to one scale in millimetres: x along the beam, y across it. A green laser of 532 nm (a box
250 mm long, from x = -420 to -170 mm) shines along the axis y = 0 square onto a grating at x = 0 (a short line with
marks). The wall stands square to the beam at x = L = 1500 mm. The five spots on it lie at y = 0, +-414 and +-943 mm
from the straight beam, the readings of the exercise: a period of 2000 nm gives X = L tan(theta_m) = 413.9 mm and
942.4 mm for the orders 1 and 2, each within 1 mm of the readings, and both readings give d = 2000 nm to 2 nm
(asserted); a ray runs from the grating to each spot. Dimension marks give the distance 1.50 m, the distance 414 mm
of the upper first spot and the distance 943 mm of the lower second spot from the straight beam.

The figure prints no angle, no period and no third spot: the exercise asks for them.
"""

import math

from _e3_12b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 1500.0
SPOTS = (414.0, 943.0)
_d, _lam = 2000.0, 532.0
assert all(abs(L * math.tan(math.asin(m * _lam / _d)) - x) < 1.0 for m, x in zip((1, 2), SPOTS, strict=True))
assert all(abs(m * _lam / math.sin(math.atan(x / L)) - _d) < 2.0 for m, x in zip((1, 2), SPOTS, strict=True))
GREEN = "#1E9B3C"                 # the drawn colour of the beams
SPOT = "#38D158"                  # the fill of the spots
YW = 1060.0                       # the half-length of the wall drawn

ALT = ("A view from above, to scale. At the left a green laser of 532 nanometres shines its beam along a horizontal "
       "axis onto a grating, a short upright line. 1.50 metres behind the grating stands a wall, square to the "
       "beam, drawn as a long upright line. Five green rays fan out from the grating to five green spots on the "
       "wall: one on the axis, two at 414 millimetres above and below it, and two at 943 millimetres above and "
       "below it. Dimension marks give the distance 1.50 metres from the grating to the wall, and the distances from "
       "the straight beam of the upper spot at 414 millimetres and of the lower spot at 943 millimetres.")


@figure("e3-12-exr-wall", size=(W(0.9), 2.7), alt=ALT)
def exr_wall(c):
    # the laser and the grating
    c.rounded_rect(-420, -32, -170, 32, 10, color="ink", width=style.CTRL, fill="muted!35")
    c.text((-170, -32), "laser, 532 nm", pos="below left", gap=2)
    c.segment((-170, 0), (0, 0), color=GREEN, width=style.CURVE)
    c.segment((0, -90), (0, 90), color="ink", width=style.CURVE)
    for k in range(-4, 5):
        c.segment((0, 20 * k), (18, 20 * k), color="ink", width=style.CONSTR)
    c.text((0, 90), "grating", pos="above", gap=2)
    # the wall
    c.polygon([(L, -YW), (L + 30, -YW), (L + 30, YW), (L, YW)], fill="muted!30", color="ink", width=style.CTRL)
    c.text((L + 15, YW), "wall", pos="above", gap=2)
    # the rays and the spots
    for y in (0.0, SPOTS[0], -SPOTS[0], SPOTS[1], -SPOTS[1]):
        c.segment((0, 0), (L, y), color=GREEN, width=style.CURVE)
        c.circle((L, y), 26, color="ink", width=style.CONSTR, fill=SPOT)
    # the distances
    yd = -YW - 110
    c.segment((0, -110), (0, yd - 40), color="muted", width=style.CONSTR)
    c.segment((L, -YW - 20), (L, yd - 40), color="muted", width=style.CONSTR)
    ph.dimension(c, (0, yd), (L, yd), None, color="ink", ext=False)
    c.text((L / 2, yd), "1.50 m", pos="below", gap=3)
    xd = L + 140
    for y in (SPOTS[0], 0.0, -SPOTS[1]):
        c.segment((L + 40, y), (xd + 40, y), color="muted", width=style.CONSTR)
    for y in (SPOTS[0], -SPOTS[1]):
        ph.dimension(c, (xd, 0), (xd, y), None, color="ink", ext=False)
        c.text((xd, y / 2), f"{round(abs(y))} mm", pos="right", gap=3)
