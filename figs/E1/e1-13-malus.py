"""E1, Chapter 13, fig:emw-malus. Malus's law I/I0 = cos^2(theta) from 0 to 180 deg.

The marks are at every 15 deg, the steps of lab:emw-malus-phone. The dashed line at 1/2 is the mean over all
angles, the fraction of unpolarized light that an ideal polarizer passes.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TH = np.arange(0, 181, 15)
assert abs(np.mean(np.cos(np.radians(np.arange(0, 180, 1))) ** 2) - 0.5) < 1e-9

ALT = ("A graph of the intensity ratio I over I 0 against the angle theta from 0 to 180 degrees. The curve cos "
       "squared theta starts at 1, falls to 0 at 90 degrees and rises to 1 again at 180 degrees. Dots mark the curve "
       "every 15 degrees. A dashed horizontal line marks the value one half.")


@figure("e1-13-malus", size=(WIDE * 0.8, 1.9), aspect="auto", alt=ALT)
def malus(c):
    fr = ph.Frame(c, (0, 180), (0, 1.1), box=(0, 0, 6, 2.6))
    fr.axes("\\theta", "I/I_0", "°", "", xticks=(0, 45, 90, 135, 180), yticks=(0, 0.5, 1), grid=True)
    fr.curve(lambda t: math.cos(math.radians(t)) ** 2, 0, 180, color="accent")
    for t in TH:
        fr.point(t, math.cos(math.radians(t)) ** 2, r=1.8)
    c.segment(fr(0, 0.5), fr(180, 0.5), color="ink", width=style.CTRL, dash="dashed")
