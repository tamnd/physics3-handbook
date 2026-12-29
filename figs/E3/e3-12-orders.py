"""E3, Chapter 12, fig:grt-orders. The orders of 600 lines/mm in the red light of 632.8 nm, at their true angles.

d = 10^6/600 nm = 1666.7 nm (D600 of _e3_12), lambda = 632.8 nm (HENE), so lambda/d = 0.3797. The grating lies along
the x axis (a short bar at the origin, and a thin line along it from -1.12 to 1.12); the light comes from below.
Every angle is measured from the normal (the y axis, dashed), positive towards +x, and the ray of the order m points
along (sin theta_m, cos theta_m), with theta_m from the grating equation sin theta_m = sin theta_i + m lambda/d
(orders of _e3_12, asserted):
(a) theta_i = 0: the orders -2 to 2 at 0, +-22.31 and +-49.41 degrees.
(b) theta_i = 30 degrees (the incoming ray comes from the lower left, its angle to the normal marked 30 degrees):
the orders -3 to 1 at -39.72, -15.03, 6.91, 30.00 and 61.60 degrees.
Each ray meets the circle of radius 1 about the origin (a thin arc) at a dot, and a dotted line drops from there to
the line along the grating, at x = sin theta_m. The marks there lie lambda/d = 0.380 apart, and one step is marked
lambda/d below the line. The rays have the lengths 1.3 and 1.75 in turn so that their labels clear each other.
"""

import math

import numpy as np

from _e3_12 import D600, HENE, W, orders
from phb.figlib import figure, style
from phb.figlib import physics as ph

LD = HENE / D600
OA = orders(HENE, D600, 0.0)
OB = orders(HENE, D600, 30.0)
assert [m for m, _ in OA] == [-2, -1, 0, 1, 2] and [m for m, _ in OB] == [-3, -2, -1, 0, 1]
assert [round(t, 2) for _, t in OA] == [-49.41, -22.31, 0.0, 22.31, 49.41]
assert [round(t, 2) for _, t in OB] == [-39.72, -15.03, 6.91, 30.0, 61.6]
assert round(LD, 3) == 0.380
XL = 1.12

ALT = ("Two panels drawn at true angles. A grating lies across the bottom, with a thin line along it and a half "
       "circle of radius 1 above it. (a) The red light comes from below, square on. Five rays leave upwards: the "
       "order 0 straight on, the orders 1 and minus 1 at 22.3 degrees on either side, and the orders 2 and minus 2 "
       "at 49.4 degrees. (b) The light comes from the lower left at 30 degrees to the normal. Five rays leave: the "
       "order 1 at 61.6 degrees, the order 0 straight on at 30 degrees, and the orders minus 1, minus 2 and minus 3 "
       "at 6.9, minus 15.0 and minus 39.7 degrees. In both panels a dotted line drops from where each ray crosses "
       "the circle to a mark on the line along the grating; the marks lie lambda over d apart.")


def panel(c, ti, ords, step):
    c.arc((0.0, 0.0), 1.0, 0.0, 180.0, color="ink", width=style.CONSTR)
    c.segment((-XL, 0.0), (XL, 0.0), color="ink", width=style.CONSTR)
    c.label((XL, 0.0), r"\sin\theta", pos="right", gap=2)
    c.segment((0.0, -1.05), (0.0, 1.2), color="ink", width=style.CTRL, dash="dashed")
    t = math.radians(ti)
    src = np.array([-math.sin(t), -math.cos(t)]) * 1.0
    c.arrow(src, (0.0, 0.0), color="accent", width=style.CURVE)
    if ti:
        c.angle((0.0, 0.0), src, (0.0, -1.0), rf"{ti:g}^\circ", r=26)
    for m, th in ords:
        s, co = math.sin(math.radians(th)), math.cos(math.radians(th))
        L = 1.75 if (m % 2 == 1) == (ti == 0) else 1.3
        tip = np.array([s, co]) * L
        c.arrow((0.0, 0.0), tip, color="accent", width=style.CURVE)
        c.label(tip, rf"m = {m}", pos=90.0 - th, gap=2)
        c.segment((s, co), (s, 0.0), color="ink", width=style.CTRL, dash="dotted")
        c.point((s, co), r=1.5)
        c.tick((s, 0.0), (0, 1), length=4.0)
    c.polygon([(-0.16, -0.035), (0.16, -0.035), (0.16, 0.035), (-0.16, 0.035)], fill="ink", color=None)
    x0, x1 = (math.sin(math.radians(ords[i][1])) for i in step)
    assert abs((x1 - x0) - LD) < 1e-12
    ph.dimension(c, (x0, 0.0), (x1, 0.0), r"\lambda/d", offset=-0.17, color="ink")


@figure("e3-12-orders", size=(W(1.0), 2.45), panels=2, share=True, alt=ALT)
def fig_orders(a, b):
    panel(a, 0.0, OA, (3, 4))
    panel(b, 30.0, OB, (2, 3))
