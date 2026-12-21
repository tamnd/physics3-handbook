"""F3, Chapter 5, fig:grd-exr-field-lines. The field F = x x + 2y y of exr:grd-field-lines.

The arrows of F at the points of a grid with the step 0.5, off the axes (each from its point, with the length
0.14 |F|, cut at 0.4), and the level curves f = 1/2 x^2 + y^2 = 0.5, 1, 2 and 3 (thin, muted). No field line is
drawn: the exercise
asks for them.
"""

import numpy as np
from _f3_05 import arrow_grid, contours, sample

from phb.figlib import HALF, figure, style


def F(x, y):
    return np.array([x, 2 * y])


def f(x, y):
    return 0.5 * x * x + y * y


BOX = (-2.2, 2.2, -2.2, 2.2)
GRID = sample(f, BOX, 160)
STEPS = np.arange(-1.75, 1.76, 0.5)                          # off the axes, so that the axes do not hide them

ALT = ("Axes x and y from minus 2 to 2. Small arrows sit at the points of a grid with a spacing of one half, "
       "between the axes. Each arrow points away from the origin, but turned toward the y axis: near the x "
       "axis it points nearly along x, near the y axis nearly along y, and in between more steeply than the "
       "line to the origin. The arrows grow longer away from the origin, and faster along y. Thin closed "
       "curves, the level curves of f, are ellipses round the origin, about 1.4 times as wide along x as "
       "along y.")


@figure("f3-05-exr-field-lines", size=(HALF + 0.4, 2.8), alt=ALT)
def field(c):
    contours(c, GRID, [0.5, 1, 2, 3], color="muted", width=style.CTRL)
    c.axes(-2.2, 2.2, -2.2, 2.2, xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], over=0.3)
    arrow_grid(c, F, STEPS, STEPS, scale=0.14, cap=0.4, centred=False)
