"""S15, Chapter 9, fig:trq-exr-ladder-painter (exr:trq-ladder-painter). A uniform ladder 5.0 m long leans on a smooth
wall at 70 degrees to the floor, with a painter of 60 kg standing 3.5 m up it, measured along it from the foot (LP_*
of _s15_09f.py). Seen from the side with the wall on the right. No forces are drawn: the reader draws the free-body
diagram. In the drawing the ladder is 3.2 units long (LAD_L of _s15_09a.py).
"""

import math

from _s15_09a import LAD_L, ladder_scene
from _s15_09f import LP_D, LP_L, LP_TH

from phb.figlib import figure
from phb.figlib import physics as ph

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
    ph.dimension(c, tuple(foot), tuple(top), r"5.0\,\mathrm{m}", offset=0.62)
    assert math.isclose(math.hypot(*(top - foot)), LAD_L)
    c.view(-2.05, 0.45, -0.25, 3.55)
