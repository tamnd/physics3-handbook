"""F3, Chapter 6, fig:dvc-opening. The flow on the surface of the water in a sink, seen from above.

A sketch of the surface flow as the sum of three plane flows: a source of strength q at the jet, (-1.5, 0), a sink of
the same strength at the drain, (1.5, 0), and a vortex of circulation Gamma = 1.2 q round the drain, counterclockwise
(units of the drawing). The arrows run away from the jet, toward the drain, and swirl round it near the hole (the
swirl is the larger part of the speed within 0.5 of the drain, asserted). Three paddle wheels float on the water: near
the jet, halfway between, and near the drain. The bowl is a rounded rectangle; the flow inside it is the free one,
with no walls.
"""

import math

import numpy as np
from _f3_06 import arrow_grid, paddle, source, vortex

from phb.figlib import FULL, figure, style, tint

Q, GAMMA = 2 * math.pi, 1.2 * 2 * math.pi
JET, DRAIN = np.array([-1.5, 0.0]), np.array([1.5, 0.0])


def point_source(x, y, q, p):
    dx, dy = x - p[0], y - p[1]
    r2 = max(dx * dx + dy * dy, 1e-12)
    return q / (2 * math.pi * r2) * np.array([dx, dy])


def flow(x, y):
    return point_source(x, y, Q, JET) + point_source(x, y, -Q, DRAIN) + vortex(x, y, GAMMA, *DRAIN)


_p = DRAIN + (0.0, 0.45)
assert math.hypot(*vortex(*_p, GAMMA, *DRAIN)) > math.hypot(*point_source(*_p, -Q, DRAIN))
assert flow(*(JET + (0.3, 0.0)))[0] > 0 and flow(*(DRAIN - (0.3, 0.0)))[0] > 0

ALT = ("A sink seen from above, drawn as a rounded rectangle, with a round spot at the left where the jet of the tap "
       "lands and a dark round hole at the right, the drain. Arrows on a grid cover the water. They point away from "
       "the jet in all directions, bend round toward the drain, and near the drain they swirl round it "
       "counterclockwise as they run in. Three small paddle wheels float on the water: one near the jet, one halfway "
       "between, and one near the drain.")


@figure("f3-06-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    x0, x1, y0, y1 = -3.2, 3.2, -1.55, 1.55
    c.rounded_rect(x0, y0, x1, y1, 0.5, color="ink", width=style.CURVE, fill=tint("ink", 0.94))
    near = lambda x, y: (math.dist((x, y), JET) < 0.32 or math.dist((x, y), DRAIN) < 0.32
                         or abs(x) > 2.95 or abs(y) > 1.3
                         or math.dist((x, y), (-2.3, 0.85)) < 0.3 or math.dist((x, y), (0.0, -0.85)) < 0.3
                         or math.dist((x, y), (2.25, 0.8)) < 0.3
                         or math.dist((x, y), JET + (0.0, -0.4)) < 0.25
                         or math.dist((x, y), DRAIN + (0.0, -0.4)) < 0.25)
    arrow_grid(c, flow, np.arange(-2.85, 2.9, 0.38), np.arange(-1.14, 1.2, 0.38), scale=0.16, cap=0.32,
               skip=near, least=0.06)
    c.circle(JET, 0.16, color="accent", width=style.VECTOR, fill=tint("accent", 0.7))
    c.circle(DRAIN, 0.16, color="ink", width=style.VECTOR, fill=tint("ink", 0.35))
    c.text(JET + (0.0, -0.2), "jet", pos="below", size="small", halo=True)
    c.text(DRAIN + (0.0, -0.2), "drain", pos="below", size="small", halo=True)
    for p, a in (((-2.3, 0.85), 10.0), ((0.0, -0.85), 35.0), ((2.25, 0.8), 60.0)):
        paddle(c, p, 0.17, angle=a)
