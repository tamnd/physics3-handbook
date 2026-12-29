"""R1, Chapter 12, fig:eqv-light. Light that bends, not to scale.

(a) A rocket of proper acceleration g, width L. A ray leaves a lamp on the left wall level, at the height Y0. In an
inertial frame it runs straight while the rocket speeds up under it, so in the rocket it follows the parabola
y = Y0 - g x^2 / (2 c^2) (eq:eqv-light-drop) and meets the right wall lower by g L^2 / (2 c^2), tilted down by
gL/c^2 (eq:eqv-light-tilt). The drawing puts the drop at DROP = 0.32 of the room; at g over L = 3 m it is
4.9e-16 m, and the tilt 3.3e-16 rad.
(b) A ray from a star passes the Sun at the distance b from its centre and bends toward it. The path is drawn as
y = Y0 - (sqrt(w^2 + s^2 x^2) - w), with the slopes +-s far away. The Earth sees the star along the tangent of the
path at the Earth, higher than the star is. The angle at the Earth is drawn about 14 degrees; past the edge of the
Sun it is 1.75 arcseconds, of which the equivalence principle gives 0.88 (eq:eqv-sun-half).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C, G = 2.99792458e8, 9.81
GMS, RS = 1.32712440018e20, 6.957e8
assert round(G * 9 / (2 * C ** 2), 18) == 4.91e-16 and round(G * 3 / C ** 2, 17) == 3.3e-16
HALF_RAD = 2 * GMS / (C ** 2 * RS)
assert round(HALF_RAD, 9) == 4.245e-6 and round(HALF_RAD * 180 / math.pi * 3600, 2) == 0.88
assert round(2 * HALF_RAD * 180 / math.pi * 3600, 2) == 1.75

L, HR, Y0, DROP = 2.0, 1.3, 1.0, 0.32


def ray_a(x: float) -> float:
    return Y0 - DROP * (x / L) ** 2


SLOPE_EXIT = -2 * DROP / L              # dy/dx at the right wall

RSUN, W, S, YB, XE = 0.45, 0.45, 0.35, 0.58, 2.0


def ray_b(x: float) -> float:
    return YB - (math.sqrt(W * W + S * S * x * x) - W)


def slope_b(x: float) -> float:
    return -S * S * x / math.sqrt(W * W + S * S * x * x)


YE = ray_b(XE)
Y_SEEN = YE - slope_b(XE) * 2 * XE      # the tangent at the Earth, carried back to x = -XE
ANGLE = math.degrees(math.atan(-slope_b(XE)))
assert 13 < ANGLE < 18 and Y_SEEN > ray_b(-XE) + 0.8

ALT = ("Two drawings side by side, not to scale. The first is a rocket drawn as a wide rectangle with a flame "
       "below it and an arrow g pointing up beside it. A lamp on the left wall sends a ray to the right. A dashed "
       "level line shows the straight path, and the accent ray curves down below it and meets the right wall "
       "lower. A dimension above the rocket gives its width L, a dimension at the right wall gives the drop g L "
       "squared over 2 c squared, and an angle alpha at the right wall marks the tilt of the ray. The second shows "
       "the Sun as a circle in the middle, a star at the left and the Earth at the right. The accent ray from the "
       "star rises a little, passes just above the Sun at the distance b from its centre, bends down and reaches "
       "the Earth. A dashed line from the Earth along the arriving ray, carried back, ends at an open star higher "
       "up, where the star is seen. A dotted line from the Earth to the true star and the dashed line make an "
       "angle theta at the Earth.")


def star(c, p, hollow=False):
    c.point(p, r=3.0, color="ink", hollow=hollow)


@figure("r1-12-light", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def light(a, b):
    a.view(-0.55, 2.75, -0.5, 1.9)
    a.path([(0, 0), (L, 0), (L, HR), (0, HR)], color="ink", width=style.AXIS, closed=True)
    a.polygon([(0.75, 0.0), (1.0, -0.32), (1.25, 0.0)], color="accent", width=style.VECTOR)
    a.rounded_rect(0.0, Y0 - 0.06, 0.16, Y0 + 0.06, 0.02, color="ink", width=style.VECTOR, fill="white")
    a.path([(0.16, Y0), (L, Y0)], color="muted", width=style.CONSTR, dash="dashed")
    pts = [(0.16 + (L - 0.16) * k / 60, 0.0) for k in range(61)]
    pts = [(x, ray_a(x)) for x, _ in pts]
    a.path(pts[:-4], color="accent", width=style.CURVE)
    a.arrow(pts[-5], pts[-1], color="accent", width=style.CURVE)
    # the arc runs anticlockwise from the second point to the third: from the ray to the level line
    a.angle((L, ray_a(L)), (L - 1.0, ray_a(L) - SLOPE_EXIT * 1.0), (L - 1.0, ray_a(L)), label=r"\alpha", r=26)
    a.path([(L - 0.75, ray_a(L)), (L, ray_a(L))], color="muted", width=style.GRID, dash="dotted")
    ph.dimension(a, (L + 0.14, Y0), (L + 0.14, ray_a(L)), r"gL^2/(2c^2)", offset=0.0)
    ph.dimension(a, (0.0, HR + 0.16), (L, HR + 0.16), "L", offset=0.0)
    a.arrow((-0.3, 0.3), (-0.3, 0.9), color="ink", width=style.VECTOR, label="g", pos="left")
    a.text((0.08, Y0 + 0.06), "lamp", pos="above right", gap=2)
    a.caption = "in the rocket"
    b.view(-2.45, 2.45, -0.75, 1.75)
    b.circle((0.0, 0.0), RSUN, color="ink", width=style.VECTOR, fill="muted!20")
    b.text((0.0, -0.12), "Sun", pos="center", gap=0)
    b.segment((0.0, 0.0), (0.0, YB), color="muted", width=style.CONSTR)
    b.label((0.0, YB * 0.55), "b", pos="right", gap=2)
    pts = [(-XE + 2 * XE * k / 80, 0.0) for k in range(81)]
    pts = [(x, ray_b(x)) for x, _ in pts]
    b.path(pts[:-4], color="accent", width=style.CURVE)
    b.arrow(pts[-5], pts[-1], color="accent", width=style.CURVE)
    b.path([(XE, YE), (-XE, Y_SEEN)], color="ink", width=style.CONSTR, dash="dashed")
    b.path([(XE, YE), (-XE, YE)], color="muted", width=style.GRID, dash="dotted")
    star(b, (-XE, ray_b(-XE)))
    star(b, (-XE, Y_SEEN), hollow=True)
    b.text((-XE, ray_b(-XE)), "star", pos="below", gap=5)
    b.text((-XE, Y_SEEN), "seen here", pos="above right", gap=4)
    b.point((XE, YE), r=2.6, color="ink")
    b.text((XE, YE), "Earth", pos="below", gap=5)
    b.angle((XE, YE), (XE - 1.0, Y_SEEN - (Y_SEEN - YE) * (2 * XE - 1.0) / (2 * XE)), (XE - 1.0, YE),
            label=r"\theta", r=34)
    b.caption = "past the Sun"
