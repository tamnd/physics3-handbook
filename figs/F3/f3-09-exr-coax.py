"""F3, Chapter 9, fig:crv-exr-coax. The cross-section of the cable of exr:crv-coax-potential, in mm.

The inner wire of radius a = 0.50 mm (shaded, at 10 V) and the outer conductor from b = 2.0 mm to 2.3 mm (shaded, at
0 V), with radial field lines between them in 12 directions, each an arrow from a to b, pointing outward from the
wire at the higher potential. The radii a and b are marked by segments from the centre.
"""

import numpy as np
from _f3_09 import polar

from phb.figlib import HALF, figure, style, tint

A, B, W = 0.5, 2.0, 0.3

ALT = ("The round cross-section of a cable. A small shaded disc at the centre, the inner wire at 10 volts, is "
       "surrounded by a wide gap and then a shaded ring, the outer conductor at 0 volts. Twelve straight arrows "
       "cross the gap from the wire to the ring, pointing outward. Two segments from the centre mark the radii "
       "a and b.")


@figure("f3-09-exr-coax", size=(HALF, 2.3), alt=ALT)
def exr_coax(c):
    c.view(-2.45, 2.45, -2.45, 2.45)
    t = np.linspace(0, 360, 181)
    ring = [polar(B + W, x) for x in t] + [polar(B, x) for x in t[::-1]]
    c.polygon(ring, color=None, fill=tint("ink", 0.8))
    for r in (B, B + W):
        c.circle((0, 0), r, color="ink", width=style.CTRL)
    c.circle((0, 0), A, color="ink", width=style.CTRL, fill=tint("accent", 0.6))
    for k in range(12):
        p = 30.0 * k + 15.0
        c.arrow(polar(A + 0.05, p), polar(B - 0.05, p), color="accent", width=style.VECTOR)
    c.segment((0, 0), polar(B, 270.0), color="ink", width=style.CTRL)
    c.segment((0, 0), polar(A, 0.0), color="ink", width=style.CTRL)
    c.label(polar(A, 0.0), "a", pos="right", gap=2)
    c.label(polar(B * 0.6, 270.0), "b", pos="right", gap=2)
    c.text((0, 0.0), "10 V", pos="above", gap=4)
    c.text(polar(B + W, 45.0), "0 V", pos="above right", gap=1)
