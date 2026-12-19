"""E1, Chapter 8, fig:bsv-exr-hairpin. A hairpin: two long straight parallel wires joined by a half circle of radius R
round the point C. The current goes in along the upper part, round the half circle and out along the lower part, so
it goes round C in one sense the whole way."""

import math

import numpy as np
from _e1_08 import current_arrow

from phb.figlib import WIDE, figure, style

ALT = ("A wire bent like a hairpin: a half circle of radius R on the left round the point C, and two long straight "
       "parallel parts to the right. Arrows show the current coming in along the upper part, round the half circle, "
       "and out along the lower part.")


@figure("e1-08-exr-hairpin", size=(WIDE * 0.75, 1.5), alt=ALT)
def hairpin(c):
    t = np.linspace(0.5 * math.pi, 1.5 * math.pi, 73)
    c.path(np.stack([np.cos(t), np.sin(t)], 1), color="ink", width=style.VECTOR)
    current_arrow(c, (3.2, 1.0), (0.0, 1.0), label="I", pos="above", at=0.4)
    current_arrow(c, (0.0, -1.0), (3.2, -1.0), label=None, at=0.6)
    c.arrow((math.cos(2.9), math.sin(2.9)), (math.cos(3.1), math.sin(3.1)), color="ink", width=style.VECTOR)
    c.point((0, 0), "C", pos="right")
    c.segment((0, 0), (math.cos(2.3), math.sin(2.3)), color="ink", width=style.CTRL)
    c.label((0.5 * math.cos(2.3), 0.5 * math.sin(2.3)), "R", pos="below left", gap=2)
