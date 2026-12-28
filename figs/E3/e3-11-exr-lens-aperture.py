"""E3, Chapter 11, fig:fop-exr-lens-aperture (exercise exr:fop-lens-aperture). A lens too small for an order.

A sketch, not to scale, with no numbers (the exercise asks for them). A narrow beam comes from the left along the
axis and crosses a grating (a vertical line with short marks) at x = 0. The grating sends the orders m = -1, 0 and 1:
the order 0 runs on along the axis, and the orders 1 and -1 leave at the slope 0.45 (in the units of the drawing).
The lens stands a distance f = 3 units away; it is a biconvex outline with its rim at the height R = 0.8, so the
orders 1 and -1 meet its plane at the heights 1.35 and -1.35, outside the rim, and pass by it; the upper one is marked
"misses the lens". The order 0 reaches the focal plane, dashed, a further f behind the lens, at the focus on the
axis. Two dimensions "f" run under the axis: from the grating to the lens and from the lens to the focal plane.
"""

import numpy as np

from _e3_11b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

FL = 3.0                          # the distance f, in units of the drawing
R = 0.8                           # the rim of the lens
SLOPE = 0.45
XEND = 4.0
assert SLOPE * FL > R + 0.4

ALT = ("A sketch, not to scale. A narrow beam comes from the left along the axis and crosses a grating. Three rays "
       "leave the grating: the order 0 straight along the axis, and the orders 1 and minus 1 at an angle above and "
       "below it. A lens stands a distance f behind the grating. The orders 1 and minus 1 reach its plane above and "
       "below its rim and pass outside it, marked misses the lens. The order 0 goes through the centre of the lens "
       "to the focus in the focal plane, a further distance f behind the lens.")


def lens(c, x, r, t=0.16):
    """A biconvex outline of half-height r and half-thickness t at x."""
    ys = np.linspace(-r, r, 41)
    bulge = t * (1 - (ys / r) ** 2)
    pts = [(x + b, y) for b, y in zip(bulge, ys)] + [(x - b, y) for b, y in zip(bulge[::-1], ys[::-1])]
    c.path(pts, color="accent", width=style.CTRL, closed=True, fill="accent!15")


@figure("e3-11-exr-lens-aperture", size=(W(0.75), 2.0), alt=ALT)
def lens_aperture(c):
    # the beam and the grating
    c.path([(-1.4, 0), (-0.06, 0)], color="accent", width=style.CURVE, arrow="->")
    c.text((-0.8, 0.0), "beam", pos="above", gap=2)
    c.segment((0, -1.05), (0, 1.05), color="ink", width=style.CTRL)
    for y in np.linspace(-0.95, 0.95, 11):
        c.segment((0, y), (-0.1, y - 0.08), color="ink", width=style.CONSTR)
    c.text((0, -1.05), "grating", pos="below", gap=2)
    # the lens and the focal plane
    lens(c, FL, R)
    c.text((FL + 0.12, -0.7), "lens", pos="right", gap=2)
    c.segment((2 * FL, -1.2), (2 * FL, 1.2), color="ink", width=style.CONSTR, dash="dashed")
    c.text((2 * FL, 1.2), "focal plane", pos="above", gap=2)
    # the orders
    c.path([(0, 0), (2 * FL, 0)], color="accent", width=style.CURVE)
    c.arrow((0, 0), (1.3, 0), color="accent", width=style.CURVE)
    c.arrow((FL, 0), (FL + 1.5, 0), color="accent", width=style.CURVE)
    c.point((2 * FL, 0), r=1.8)
    c.label((FL + 0.75, 0), "m = 0", pos="above", gap=2)
    for s in (1, -1):
        c.path([(0, 0), (XEND, s * SLOPE * XEND)], color="accent", width=style.CURVE)
        c.arrow((0, 0), (1.3, s * SLOPE * 1.3), color="accent", width=style.CURVE)
        c.label((XEND, s * SLOPE * XEND), f"m = {s}", pos="right", gap=2)
    c.text((FL - 0.1, SLOPE * (FL - 0.1) + 0.04), "misses the lens", pos="above left", gap=1)
    # the distances
    yd = -2.25
    ph.dimension(c, (0, yd), (FL, yd), None, color="ink")
    ph.dimension(c, (FL, yd), (2 * FL, yd), None, color="ink")
    c.label((FL / 2, yd), "f", pos="below", gap=2)
    c.label((1.5 * FL, yd), "f", pos="below", gap=2)
