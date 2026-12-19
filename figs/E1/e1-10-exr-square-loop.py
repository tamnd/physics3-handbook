"""E1, Chapter 10, fig:far-exr-square-loop. A square loop of side a moves at the constant speed v through a region of
width 2a with a uniform field into the page (Problem far-square-loop).

The loop starts with its right side at x = -a/2, to the left of the region from x = 0 to x = 2a. Not to scale.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_10 import b_grid

A = 1.0                        # the side of the loop
X0, X1 = 0.0, 2 * A            # the region of the field
Y0, Y1 = -0.45, 1.45           # the region extends above and below the loop
XR = -0.5 * A                  # the right side of the loop at the start
LX0, LY0 = XR - A, 0.0         # the lower left corner of the loop

assert X1 - X0 == 2 * A and XR == -0.5 * A

ALT = ("A view from above. A shaded strip from x equal to 0 to x equal to 2a holds crosses for a uniform field into "
       "the page. A square loop of side a is to the left of the strip, with its right side at half of a from the "
       "strip. An arrow v shows that it moves to the right.")


@figure("e1-10-exr-square-loop", size=(WIDE, 1.9), alt=ALT)
def square_loop(c):
    c.region([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="accent", k=0.9)
    c.segment((X0, Y0), (X0, Y1), color="muted", width=style.CTRL, dash="dashed")
    c.segment((X1, Y0), (X1, Y1), color="muted", width=style.CTRL, dash="dashed")
    b_grid(c, X0 + 0.25, X1 - 0.25, Y0 + 0.25, Y1 - 0.25, 0.375, sign=-1)
    c.label((X1, Y1 - 0.25), r"\mathbf{B}", pos="right", color="accent", gap=4)
    # the loop
    sq = [(LX0, LY0), (LX0 + A, LY0), (LX0 + A, LY0 + A), (LX0, LY0 + A)]
    c.polygon(sq, color="ink", width=style.CURVE)
    c.arrow((XR + 0.06, 0.5 * A), (XR + 0.38, 0.5 * A), color="ink", width=style.VECTOR, label=r"\mathbf{v}",
            pos="above", at=0.45)
    ph.dimension(c, (LX0, LY0), (LX0, LY0 + A), "a", offset=0.22)
    ph.dimension(c, (X0, Y1), (X1, Y1), "2a", offset=0.25)
    # the x axis
    c.arrow((LX0 - 0.3, Y0 - 0.3), (X1 + 0.5, Y0 - 0.3), color="ink", width=style.AXIS, label="x", pos="right")
    c.tick((X0, Y0 - 0.3), (0, 1))
    c.label((X0, Y0 - 0.3), "0", pos="below", size="footnotesize", tick=True, gap=2.6)
    c.tick((X1, Y0 - 0.3), (0, 1))
