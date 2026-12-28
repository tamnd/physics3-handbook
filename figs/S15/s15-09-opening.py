"""S15, Chapter 9, fig:trq-opening. Left: a painter about halfway up a light ladder (3.2 units long, at 70 degrees)
that leans on a smooth wall, with a brush on the wall. Right: the same ladder alone, with the four forces on it at
their points: the push of the wall at the top (away from the wall), the push of the ground at the foot (up), the
friction of the ground at the foot (toward the wall) and the push of the painter's feet on the rung (down). The
arrows are not to scale: the push of the wall and the friction are drawn shorter than the two up and down forces.
The colours are those of the kinds of force (normal, friction, push), so the figure has no accent.
"""

from _s15_09a import LAD_ANGLE, LAD_L, ladder, ladder_scene

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

DX = 2.95                      # the shift of the ladder alone to the right
UPDOWN, ACROSS = 1.0, 0.5      # the lengths of the arrows in the drawing

ALT = ("Left: a wall on the right and the ground. A ladder leans with its top on the wall and its foot on the "
       "ground, with a tin of paint on the ground. A stick painter stands on a rung about halfway up and holds the ladder with one hand and a brush "
       "on the wall with the other. Right: the same ladder by itself, with four arrows. At the top, a short arrow points "
       "away from the wall, marked wall. At the foot, a long arrow points up, marked ground, and a short arrow "
       "points toward the wall, marked friction. From the rung where the painter stands, a long arrow points down, "
       "marked painter.")


def tin(c, x):
    """A tin of paint on the ground at x, with its handle."""
    c.polygon([(x - 0.13, 0.0), (x + 0.13, 0.0), (x + 0.13, 0.3), (x - 0.13, 0.3)], fill="light", color="ink",
              width=style.VECTOR)
    c.arc((x, 0.3), 0.12, 0, 180, color="ink", width=style.VECTOR)


@figure("s15-09-opening", size=(5.2, 3.1), alt=ALT)
def opening(c):
    ladder_scene(c, LAD_ANGLE, brush=True, ground=1.25)
    tin(c, -1.85)
    foot = np.array([DX - LAD_L * np.cos(np.radians(LAD_ANGLE)), 0.0])
    top, u = ladder(c, foot, LAD_ANGLE, LAD_L)
    feet = foot + 0.5 * LAD_L * u
    ph.force(c, top, (-ACROSS, 0.0), r"\text{wall}", kind="normal", pos="above")
    ph.force(c, foot, (0.0, UPDOWN), r"\text{ground}", kind="normal", pos="left")
    ph.force(c, foot, (ACROSS, 0.0), r"\text{friction}", kind="friction", pos="below")
    ph.force(c, feet, (0.0, -UPDOWN), r"\text{painter}", kind="push", pos="right")
