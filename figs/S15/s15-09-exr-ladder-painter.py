"""S15, Chapter 9, fig:trq-exr-ladder-painter (exr:trq-ladder-painter). A uniform ladder 5.0 m long leans on a smooth
wall at 70 degrees to the floor, with a painter of 60 kg standing 3.5 m up it, measured along it from the foot (LP_*
of _s15_09f.py). Seen from the side with the wall on the right. No forces are drawn: the reader draws the free-body
diagram. In the drawing the ladder is 3.2 units long (LAD_L of _s15_09a.py).
"""

import math

import numpy as np
from _s15_09a import LAD_L, ladder_scene
from _s15_09f import LP_D, LP_L, LP_TH

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

assert (LP_L, LP_TH, LP_D) == (5.0, 70.0, 3.5)

ALT = ("A wall on the right and a level floor. A ladder leans on the wall, and an angle of 70 degrees is marked "
       "between the floor and the ladder at its foot. A stick painter stands on the ladder, high up, and holds it "
       "with both hands. Below the ladder, a double arrow marked 3.5 m runs along it from the foot to the feet of the "
       "painter. Above it, a double arrow marked 5.0 m runs along the whole ladder.")

H = 1.75 / LP_L * LAD_L          # the painter, 1.75 m tall, to the scale of the drawing


@figure("s15-09-exr-ladder-painter", size=(2.7, 3.1), alt=ALT)
def ladder_painter(c):
    foot, top, feet = ladder_scene(c, LP_TH, length=LAD_L, h=H, at=LP_D / LP_L, ground=0.75)
    c.angle(tuple(foot), (foot[0] + 1.0, 0.0), tuple(top), label=rf"{LP_TH:.0f}^\circ", r=16)
    ph.dimension(c, tuple(foot), tuple(feet), r"3.5\,\mathrm{m}", offset=-0.28)
    # The 5.0 m mark sits left of the ladder. The head of the painter rises above the top, so the extension line
    # at the top starts beyond the head (a gap, as in a drawing), not at the top itself.
    u = (top - foot) / LAD_L
    n = np.array([-u[1], u[0]])
    head = feet + np.array([-0.04 * H, 0.87 * H])                # the head of painter() in _s15_09a.py
    gap = float(np.dot(head - top, n)) + 0.085 * H + 0.05
    off, end = 0.75, 0.75 + 0.15
    assert 0.3 < gap < off - 0.1
    ph.dimension(c, tuple(foot), tuple(top), r"5.0\,\mathrm{m}", offset=off, ext=False)
    c.path([tuple(foot), tuple(foot + end * n)], color="muted", width=style.CONSTR)
    c.path([tuple(top + gap * n), tuple(top + end * n)], color="muted", width=style.CONSTR)
    assert math.isclose(math.hypot(*(top - foot)), LAD_L)
    c.view(-2.2, 0.45, -0.25, 3.55)
