"""R1, Chapter 12, fig:eqv-light. Light that bends, not to scale.

(a) A rocket of proper acceleration g, width L. A ray leaves a lamp on the left wall level, at the height Y0. In an
inertial frame it runs straight while the rocket speeds up under it, so in the rocket it follows the parabola
y = Y0 - g x^2 / (2 c^2) (eq:eqv-light-drop) and meets the right wall lower by g L^2 / (2 c^2), tilted down by
gL/c^2 (eq:eqv-light-tilt). The drawing puts the drop at DROP = 0.32 of the room; at g over L = 3 m it is
4.9e-16 m, and the tilt 3.3e-16 rad.
(b) A ray from a distant star comes in at the left edge, passes the Sun at the distance b from its centre and bends
toward it. The path is drawn as y = Y0 - (sqrt(w^2 + s^2 x^2) - w). A dotted line carries on the first direction of
the ray, the tangent at the left edge, and the dashed line carries the arriving ray back from the Earth. The two meet
above the Sun at the bend theta, drawn about 33 degrees; past the edge of the Sun it is 1.75 arcseconds, of which the
equivalence principle gives 0.88 (eq:eqv-sun-half). The star is far away, so it is seen shifted by theta too.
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

RSUN, W, S, YB, XE, XL = 0.45, 0.45, 0.35, 0.58, 2.0, 2.4


def ray_b(x: float) -> float:
    return YB - (math.sqrt(W * W + S * S * x * x) - W)


def slope_b(x: float) -> float:
    return -S * S * x / math.sqrt(W * W + S * S * x * x)


YE, Y_IN = ray_b(XE), ray_b(-XL)        # the ray comes in at the left edge, x = -XL
M_IN, M_OUT = slope_b(-XL), slope_b(XE)
Y_SEEN = YE - M_OUT * (XE + XL)         # the tangent at the Earth, carried back to x = -XL
Y_ON = Y_IN + M_IN * (XE + XL)          # the first direction, carried on to x = XE
X_MEET = (YE - M_OUT * XE - Y_IN - M_IN * XL) / (M_IN - M_OUT)
Y_MEET = Y_IN + M_IN * (X_MEET + XL)    # where the two tangents cross
THETA = math.degrees(math.atan(M_IN) - math.atan(M_OUT))
assert 30 < THETA < 36 and abs(X_MEET) < 0.2 and Y_MEET > YB + 0.15 and Y_SEEN < 1.55

ALT = ("Two drawings side by side, not to scale. The first is a rocket drawn as a wide rectangle with a flame "
       "below it and an arrow g pointing up beside it. A lamp on the left wall sends a ray to the right. A dashed "
       "level line shows the straight path, and the accent ray curves down below it and meets the right wall "
       "lower. A dimension above the rocket gives its width L, a dimension at the right wall gives the drop g L "
       "squared over 2 c squared, and an angle alpha at the right wall marks the tilt of the ray. The second shows "
       "the Sun as a circle in the middle and the Earth at the right. The accent ray comes in at the left edge from "
       "a distant star, rises a little, passes just above the Sun at the distance b from its centre, bends down "
       "and reaches the Earth. A dotted line carries the first direction of the ray on past the Sun. A dashed "
       "line from the Earth along the arriving ray, carried back, ends at an open star at the upper left, the "
       "direction in which the star is seen. The dotted and the dashed line cross above the Sun, and the angle "
       "theta between them is the bend. The star is far away, so it is seen shifted by theta too.")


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
    b.text((0.0, -0.24), "Sun", pos="center", gap=0)
    b.segment((0.0, 0.0), (0.0, YB), color="muted", width=style.CONSTR)
    b.label((0.0, YB * 0.55), "b", pos="right", gap=2)
    pts = [(-XL + (XE + XL) * k / 88, 0.0) for k in range(89)]
    pts = [(x, ray_b(x)) for x, _ in pts]
    b.path(pts[:-4], color="accent", width=style.CURVE)
    b.arrow(pts[-5], pts[-1], color="accent", width=style.CURVE)
    b.path([(XE, YE), (-XL, Y_SEEN)], color="ink", width=style.CONSTR, dash="dashed")
    b.path([(-XL, Y_IN), (XE, Y_ON)], color="muted", width=style.CONSTR, dash="dotted")
    star(b, (-XL, Y_SEEN), hollow=True)
    b.text((-XL, Y_IN), "from a distant star", pos="below right", gap=4)
    b.text((-XL, Y_SEEN), "seen in this direction", pos="above right", gap=4)
    b.point((XE, YE), r=2.6, color="ink")
    b.text((XE, YE), "Earth", pos="below", gap=5)
    # the arc runs anticlockwise from the second point to the third: from the arriving ray to the first direction
    b.angle((X_MEET, Y_MEET), (XE, YE), (XE, Y_ON), label=r"\theta", r=34)
    b.caption = "past the Sun"
