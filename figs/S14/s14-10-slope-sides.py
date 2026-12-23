"""S14, Chapter 10, fig:frc-slope-sides (sec:frc-slope-parts). A board as a slope seen from the side: a right triangle
with the length L along the board, the height h straight up and the base d along the floor, in the ratio
1.0 : 0.60 : 0.80 (the board of ex:frc-book-parts, BOOK_* of _s14_10a.py), and the mark of the right angle between
h and d. No numbers.
"""

import numpy as np

from _s14_10a import BOOK_D, BOOK_H, BOOK_L, ramp

from phb.figlib import figure
from phb.figlib import physics as ph

S = 2.2                        # units of the drawing for each metre

ALT = ("A right triangle seen from the side, standing on the floor: a slope that rises to the right. Its long side, "
       "along the slope, is marked L. Its upright side on the right is marked h, and its side along the floor is "
       "marked d. A small square marks the right angle between h and d.")


@figure("s14-10-slope-sides", size=(4.0, 1.7), alt=ALT)
def slope_sides(c):
    L, h, d = S * BOOK_L, S * BOOK_H, S * BOOK_D
    s = ramp(c, 0.0, L, h, ground=(0.25, 0.25))
    c.right_angle((d, 0.0), (0.0, 0.0), (d, h), s=7)
    mid = s.at(L / 2, 0.0)
    c.label(tuple(mid + 0.06 * s.n), "L", pos="above left", gap=2)
    c.label((d, h / 2), "h", pos="right", gap=5)
    c.label((d / 2, 0.0), "d", pos="below", gap=9)
