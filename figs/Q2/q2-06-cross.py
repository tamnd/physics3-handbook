"""Q2, Chapter 6, fig:cmt-cross. A tall slit and the light far behind it: the product of two single-slit patterns.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_06 import near  # noqa: E402

TALL = 4


def light(u):
    return 1.0 if u == 0 else (math.sin(math.pi * u) / (math.pi * u)) ** 2


def shade(i):
    return round(16 * i ** (1 / 2.6)) / 16


assert near(light(1), 0, 9) and near(light(0.4429), 0.5, 3)
ALT = ("Picture a: a dark sheet with a white opening four times as tall as it is wide. Picture b: a white wall with a dark "
       "spot in the middle, four times as wide as it is tall. Weaker spots stand in a row at its left and right, and "
       "flatter ones above and below it, so that the whole looks like a cross.")


@figure("q2-06-cross", size=(FULL, 2.0), panels=2, share=True, alt=ALT)
def cross(a, b):
    a.region([(-2.6, -1.5), (2.6, -1.5), (2.6, 1.5), (-2.6, 1.5)], color="muted", k=0.45)
    a.region([(-0.2, -0.8), (0.2, -0.8), (0.2, 0.8), (-0.2, 0.8)], color="ink", k=1.0)
    dx, dy = 0.05, 0.03
    nx, ny = 51, 49
    for j in range(-ny, ny + 1):
        row = [shade(light(i * dx) * light(j * dy * TALL)) for i in range(-nx, nx + 1)]
        i = 0
        while i < len(row):
            k = i
            while k + 1 < len(row) and row[k + 1] == row[i]:
                k += 1
            if row[i]:
                x0, x1, y = (i - nx - 0.5) * dx, (k - nx + 0.5) * dx, j * dy
                b.region([(x0, y - dy / 2), (x1, y - dy / 2), (x1, y + dy / 2), (x0, y + dy / 2)], color="ink", k=1 - row[i])
            i = k + 1
    b.path([(-2.6, -1.5), (2.6, -1.5), (2.6, 1.5), (-2.6, 1.5)], color="muted", width=style.AXIS, closed=True)
    for c in (a, b):
        c.view(-2.65, 2.65, -1.55, 1.55)
    a.caption, b.caption = "the slit", "the light on the wall"
