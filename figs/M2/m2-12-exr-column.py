"""M2, Chapter 12, exercise exr:itf-column-speaker. A column speaker: N = 6 small drivers in a vertical line,
d = 0.15 m apart, all in phase. A listener far away sees the column at the angle theta from the perpendicular
bisector (the horizontal through the middle of the column). The column is to scale; the listener is not (far away)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Six small speakers in a vertical column, 0.15 metres apart. A dashed horizontal line leaves the middle of "
       "the column. A second line leaves the middle at an angle theta above it and goes to a listener far away.")

N, D = 6, 0.15


@figure("m2-12-exr-column", size=(0.6 * FULL, 1.9), alt=ALT)
def column(c):
    ys = (np.arange(N) - (N - 1) / 2) * D
    for y in ys:
        c.path([(-0.05, y - 0.05), (0.0, y - 0.05), (0.0, y + 0.05), (-0.05, y + 0.05)], color="ink",
               width=style.VECTOR, closed=True, fill="light")
        c.path([(0.0, y - 0.03), (0.05, y - 0.06), (0.05, y + 0.06), (0.0, y + 0.03)], color="ink",
               width=style.VECTOR)
    L, th = 1.25, math.radians(22)
    c.path([(0.05, 0), (L, 0)], color="muted", width=style.CTRL, dash="dashed")
    far = np.array([L * math.cos(th), L * math.sin(th)])
    c.path([(0.05, 0.0), far], color="ink", width=style.CTRL)
    c.angle((0.05, 0.0), (L, 0.0), far, label="\\theta", r=26)
    ph.person(c, far + np.array([0.06, -0.12]), h=0.24)
    c.text(far + np.array([0.06, 0.12]), "listener", pos="above", gap=2)
    ph.dimension(c, (-0.05, ys[-2]), (-0.05, ys[-1]), "0.15\\ \\mathrm{m}", offset=0.12)
