"""M1, Chapter 4, fig:exr-hold-on-slope. The figure of exr:hold-on-slope.

A block of 4.0 kg on a slope at 35 degrees with mu_s = 0.30. tan 35 = 0.70 > 0.30, so the block slides without help.
A force F along the slope, up the slope, holds it: from 12.9 N (friction up the slope at its limit) to 32.2 N
(friction down the slope at its limit).
"""

import math

from _m1_04 import PUSH, add, force, mul, slope_block

from phb.figlib import HALF, figure

TH = 35.0
assert math.tan(math.radians(TH)) > 0.30

ALT = ("A block on a rough slope that rises at 35 degrees to the right. An arrow labelled F pushes the block up the "
       "slope, parallel to the slope, from its lower side.")


@figure("m1-04-exr-hold-on-slope", size=(HALF, 1.9), alt=ALT)
def hold(c):
    centre, p, u, n = slope_block(c, TH, base=3.0, s=1.6, w=0.7, h=0.45)
    c.label(add(centre, mul(0.3, n)), "4.0\\,\\mathrm{kg}", pos="above left", size="footnotesize")
    start = add(centre, mul(-1.25, u))
    force(c, start, mul(0.85, u), "\\mathbf{F}", color=PUSH, pos="above left", at=0.5)
