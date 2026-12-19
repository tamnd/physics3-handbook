"""E1, Chapter 7, fig:mag-circle. A positive charge on a circle in a uniform field into the page.

B = -B z. At the bottom of the circle v = +v x and F = q v x B = q v B (x cross -z) = +q v B y: up, toward the
centre. So a positive charge goes round against the turn of a clock. The radius is r = m v/(q B).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_07 import charge, crosses

R = 1.0
assert np.cross([1.0, 0, 0], [0, 0, -1.0])[1] > 0      # at the bottom, moving right: the force is up

ALT = ("A circle in a region of crosses, a field into the page. A positive charge goes round the circle against "
       "the turn of a clock. At three points the velocity v is drawn along the circle and the force F toward the "
       "centre. A radius from the centre is labelled r.")


@figure("e1-07-circle", size=(WIDE * 0.75, 2.5), alt=ALT)
def circle(c):
    crosses(c, -1.75, 1.75, -1.5, 1.5, step=0.5, size=0.05,
            skip=lambda x, y: abs(math.hypot(x, y) - R) < 0.2 or math.hypot(x, y) < 0.15)
    c.circle((0, 0), R, color="ink", width=style.CURVE)
    c.point((0, 0), r=1.6)
    c.segment((0, 0), (R * math.cos(math.radians(150)), R * math.sin(math.radians(150))), color="muted",
              width=style.CTRL, dash="dashed")
    c.label((0.5 * R * math.cos(math.radians(150)), 0.5 * R * math.sin(math.radians(150))), "r", pos="above")
    for ang in (270, 30, 150 + 60):
        t = math.radians(ang)
        p = R * np.array([math.cos(t), math.sin(t)])
        tang = np.array([-math.sin(t), math.cos(t)])          # counterclockwise
        charge(c, p, 1, r=0.11)
        c.arrow(p + 0.13 * tang, p + 0.65 * tang, color="ink", width=style.VECTOR,
                label=r"\mathbf{v}" if ang == 270 else None, pos="below")
        ph.force(c, p - 0.13 * p / R, -0.5 * p / R, r"\mathbf{F}" if ang == 270 else None, pos="right")
    c.label((1.8, 1.5), r"\mathbf{B}", pos="right", color="accent")
