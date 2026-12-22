"""F4, Chapter 2, fig:ctr-poles. Simple and double poles.

(a) The level curves |f| = 0.5, 1, 2 and 4 of f = 1/(z^2 + 1) (ph.contour of |z^2 + 1| = 1/level), round the
simple poles at +-i (dots): the levels 2 and 4 are small closed curves round each pole, the level 1 is the figure
eight |z - i||z + i| = 1 through 0, and the level 0.5 is one oval round both. (b) |f| against the distance s from
the pole at i along the imaginary axis upward, z = i(1 + s), so |z^2 + 1| = s(2 + s), on logarithmic scales for
0.01 <= s <= 10: 1/(s(2 + s)) for 1/(z^2 + 1) (ink) and its square for 1/(z^2 + 1)^2 (accent). The slopes of the
two graphs between s = 0.01 and 0.02 are -1.007 and -2.014 (asserted), close to -1 and -2.
"""

import math

import numpy as np
from _f4_01 import zaxes
from _f4_02 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = [0.5, 1, 2, 4]
S = np.logspace(-2, 1, 301)
F1 = 1 / (S * (2 + S))
F2 = F1 ** 2


def slope(y, i, j):
    return (math.log10(y[j]) - math.log10(y[i])) / (math.log10(S[j]) - math.log10(S[i]))


I2 = int(np.argmin(np.abs(S - 0.02)))
assert abs(S[I2] - 0.02) < 1e-3
assert round(slope(F1, 0, I2), 3) == -1.007 and round(slope(F2, 0, I2), 3) == -2.014


def mod(x, y):
    return abs(complex(x, y) ** 2 + 1)


ALT = ("(a) A plane with axes x and y and dots at i and minus i. Small closed curves surround each dot; a figure "
       "eight passes through the origin round both dots; one larger oval surrounds both. (b) A graph on logarithmic "
       "scales of the size of each function against the distance from the pole, from 0.01 to 10. Both graphs fall "
       "along straight lines near the pole, the coloured one twice as steep as the dark one, and both bend down "
       "farther away.")


@figure("f4-02-poles", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def poles(a, b):
    box = (-2.0, 2.0, -2.0, 2.0)
    a.view(-2.3, 2.6, -2.3, 2.5)
    zaxes(a, -2.1, 2.1, -2.1, 2.1, xticks=[-1, 1], yticks=[], xticklabels=["", ""])
    a.label((-1.0, 0.0), "-1", pos="below left", gap=3)      # outside the level 0.5, which passes through -1 and 1
    a.label((1.0, 0.0), "1", pos="below right", gap=3)
    for lev in LEVELS:
        for pts in ph.contour(mod, box, 1 / lev, n=260):
            a.path(pts, color="ink", width=style.VECTOR)
    for y in (1.0, -1.0):
        a.point((0.0, y), r=2.0)
    a.caption = "levels of a simple pole"

    xs, xl = log_ticks(-2, 1)
    ys, yl = log_ticks(-4, 4)
    f = ph.Frame(b, (-2, 1), (-5, 4), box=(0, 0, 2.4, 1.9))
    f.axes("s", "|f|", xticks=xs, yticks=ys[::2], xticklabels=xl, yticklabels=yl[::2], grid=True)
    f.curve((np.log10(S), np.log10(F1)), color="ink", width=style.CURVE)
    f.curve((np.log10(S), np.log10(F2)), color="accent", width=style.CURVE)
    b.caption = "near the pole"
