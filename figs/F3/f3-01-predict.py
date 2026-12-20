"""F3, Chapter 1, fig:vec-predict. Two pulls of 30 N each on a ring, at 0, 90, 120 and 180 degrees to each other.

The reader predicts the size of the sum before reading on; @exr:vec-predict-check finds 60, 42.4, 30 and 0 N. At 0
degrees the two arrows lie on one line, so the second is drawn a little above the first.
"""

import numpy as np
from _f3_01 import pol, ring

from phb.figlib import FULL, figure, style

ANGLES = (0, 90, 120, 180)
L = 1.0                                     # 30 N

ALT = ("Four small drawings of a ring with two arrows of 30 N each. In the first the two arrows point the same way, "
       "to the right. In the second they are at a right angle. In the third they are at 120 degrees. In the fourth "
       "they point in opposite directions.")


@figure("f3-01-predict", size=(FULL, 1.45), panels=4, share=True, alt=ALT)
def predict(*cs):
    for c, th in zip(cs, ANGLES, strict=True):
        if th == 0:
            for dy, name in ((0.07, "30\\ \\mathrm{N}"), (-0.07, None)):
                c.arrow((0.12, dy), (0.12 + L, dy), color="accent", width=style.CURVE, label=name,
                        pos="above")
        else:
            c.arrow(pol(0.12, 0), pol(0.12 + L, 0), color="accent", width=style.CURVE, label="30\\ \\mathrm{N}",
                    pos="below")
            c.arrow(pol(0.12, th), pol(0.12 + L, th), color="accent", width=style.CURVE)
            c.angle((0, 0), (1, 0), pol(1, th), r=13)
        ring(c)
        c.view(-1.25, 1.25, -0.45, 1.2)
        c.caption = f"${th}^\\circ$"
