"""S15, Chapter 1, fig:fan-exr-skier (exr:fan-skier). A skier of 72 kg goes straight down a slope of 18 degrees (SK_*
of _s15_01c.py), which falls to the right: a stick person upright on two skis along the slope, with a pole, an open
arrow for her velocity down the slope, and the 18 degree mark at the foot. No forces (the reader draws those).
"""

import numpy as np

from _s15_01c import SK_M, SK_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SK_M, SK_T) == (72.0, 18.0)

ALT = ("A straight slope falls from the upper left to the lower right, with its angle at the foot marked 18 degrees. "
       "A skier stands upright on two skis along the slope, about halfway down, with a pole in her front hand. She is "
       "marked 72 kg. A thin arrow above her points down along the slope, marked v.")


@figure("s15-01-exr-skier", size=(3.6, 1.7), alt=ALT)
def skier(c):
    s = ph.incline(c, (0.0, 0.0), base=4.0, angle=SK_T, rising="left", label=r"18^\circ")
    u = -s.u                                  # down the slope, to the right
    a, b = s.at(1.55, 0.03), s.at(2.45, 0.03)
    c.path([tuple(b), tuple(a), tuple(a + 0.07 * u + (0.0, 0.05))], color="ink", width=1.4)
    feet = s.at(2.0, 0.04)
    hand = ph.person(c, tuple(feet), h=0.72, arm=-35.0, lean=0.06)
    c.path([tuple(hand), tuple(s.at(1.55 - 0.05, 0.0))], color="ink", width=style.CTRL)
    c.label(tuple(feet + (-0.32, 0.45)), r"72\,\mathrm{kg}", pos="left", gap=2)
    p = s.at(2.2, 1.05)
    c.arrow(tuple(p), tuple(p + 0.7 * u), color="ink", width=style.CTRL, label="v", pos="above right")
    c.view(-4.3, 0.5, -0.25, 2.2)
