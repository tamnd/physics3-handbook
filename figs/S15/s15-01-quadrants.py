"""S15, Chapter 1, fig:fan-quadrants (sec:fan-components). Four forces of the same size from one point, at 30, 150,
210 and 330 degrees from the positive x axis, each at 30 degrees to the x axis, one in each quarter of the plane.
Thin lines through the point mark the x and y axes. Each force carries the signs of its two components. No numbers.
"""

import numpy as np

from _s15_01a import unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 1.0
O = np.array([0.0, 0.0])
CASES = ((30.0, r"F_x > 0,\ F_y > 0", "right"), (150.0, r"F_x < 0,\ F_y > 0", "left"),
         (210.0, r"F_x < 0,\ F_y < 0", "left"), (330.0, r"F_x > 0,\ F_y < 0", "right"))

ALT = ("A dot where a horizontal x axis and an upright y axis cross. Four arrows of the same length start at the "
       "dot, one in each quarter: up and to the right, up and to the left, down and to the left, and down and to "
       "the right, each at the same small angle to the x axis. Beside each tip stand the signs of its two "
       "components: F x greater than 0 and F y greater than 0 for the arrow up and to the right; F x less than 0 "
       "and F y greater than 0 up and to the left; F x less than 0 and F y less than 0 down and to the left; F x "
       "greater than 0 and F y less than 0 down and to the right.")


@figure("s15-01-quadrants", size=(4.6, 1.9), alt=ALT)
def quadrants(c):
    c.path([(-1.25, 0.0), (1.25, 0.0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0.0, -0.8), (0.0, 0.8)], color="muted", width=style.AXIS, arrow="->")
    c.label((1.25, 0.0), "x", pos="right", color="muted", gap=2)
    c.label((0.0, 0.8), "y", pos="above", color="muted", gap=2)
    for t, words, pos in CASES:
        ph.force(c, O, F * unit(t))
        c.label(tuple(O + F * unit(t)), words, pos=pos, gap=3)
    c.point(tuple(O))
