"""M3, Chapter 1, fig:cns-exr-ladder. A ladder of length l with its top on a smooth wall and its foot on a smooth
floor, for exr:cns-ladder. The angle theta is from the wall; the centre of the ladder moves on the dashed circle of
radius l/2 about the corner."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(35)
L = 2.0

ALT = ("A wall on the left and a floor at the bottom meet at a corner. A ladder leans from the floor to the wall. "
       "The angle theta is between the wall and the ladder at its top. A dot marks the middle of the ladder, on a "
       "dashed quarter circle about the corner.")


@figure("m3-01-exr-ladder", size=(0.5 * FULL, 2.4), alt=ALT)
def ladder(c):
    c.view(-0.35, 1.6, -0.3, 2.05)
    ph.wall(c, 0.0, 0.0, 1.95, side="left")
    ph.ground(c, 0.0, 1.5, 0.0)
    top = np.array([0.0, L * math.cos(TH)])
    foot = np.array([L * math.sin(TH), 0.0])
    a = np.linspace(0, math.pi / 2, 60)
    c.path(np.stack([0.5 * L * np.cos(a), 0.5 * L * np.sin(a)], axis=1), color="muted", width=style.CTRL,
           dash="dashed")
    c.segment(top, foot, color="ink", width=2.0)
    c.angle(top, (0, 0), foot, r"\theta", r=18)
    mid = (top + foot) / 2
    c.point(mid, r=2.2)
    c.label((top + mid) / 2, "l", pos="above right", gap=3)
