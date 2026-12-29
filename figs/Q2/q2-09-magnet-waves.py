"""Q2, Chapter 9, fig:spn-magnet-waves. The two densities of an atom in a magnet with a gradient, at four times.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import near  # noqa: E402

SHIFT = 0.36  # half of the distance of the two packets, in units of their spread, at the first of the equal times
LOW = 0.78  # the scale of the drawing along the height


def bell(z):
    return math.exp(-z * z / 2)


assert near(SHIFT * 9, 3.24, 2)
ALT = ("Four pictures side by side, for the times 0, 1, 2 and 3 in equal steps. In each a line stands for the height, and two bell curves "
       "bulge from it to the right. At first the red and the black one lie on each other. At the second time they are a little apart, and "
       "at the third time they still overlap. At the fourth time the red one is high up, the black one is far down, and "
       "almost nothing is left between them.")


@figure("q2-09-magnet-waves", size=(FULL, 2.7), alt=ALT)
def magnet_waves(c):
    for i in range(4):
        x = 4.2 * i
        c.arrow((x, -6 * LOW), (x, 6.3 * LOW), color="muted", width=style.AXIS)
        c.label((x, 6.3 * LOW), "z", pos="right", size="footnotesize", gap=4)
        for s, color, dash in ((-1, "ink", "solid"), (1, "accent", "dashed" if i == 0 else "solid")):
            mid = s * SHIFT * i * i
            c.path([(x + 2.6 * bell(z / 10 - mid), LOW * z / 10) for z in range(-60, 61)], color=color, width=style.CURVE, dash=dash)
        c.label((x + 1.2, -6 * LOW), "t = 0" if i == 0 else ("t = T" if i == 1 else f"t = {i}T"), pos="below", size="footnotesize", gap=4)
    c.label((12.6 + 2.6, LOW * SHIFT * 9), r"|\psi_+|^2", pos="right", size="footnotesize", gap=4, color="accent")
    c.label((12.6 + 2.6, -LOW * SHIFT * 9), r"|\psi_-|^2", pos="right", size="footnotesize", gap=4)
    c.view(-0.6, 17.6, -5.8, 5.4)
