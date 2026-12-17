"""M1, Chapter 1, fig:numeric-derivative-noise. Velocities from a simulated video of a fall at 240 frames per second.

The positions are y = -g t^2 / 2 plus a random error with sigma = 1 mm (seeded, so the figure is the same each time).
Forward differences over m frames are placed at the middle of their step, where they are exact for the model. For
m = 1 they scatter by sqrt(2) * 1 mm * 240/s = 0.34 m/s; for m = 10 by 0.034 m/s.
"""

import math
import random

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure, style

FPS, SIG, N = 240, 0.001, 121
DT = 1 / FPS
rng = random.Random(1)
Y = [-G_MODEL * (k * DT) ** 2 / 2 + rng.gauss(0, SIG) for k in range(N)]
assert abs(math.sqrt(2) * SIG / DT - 0.34) < 0.005


def diffs(m):
    return [((k + m / 2) * DT, (Y[k + m] - Y[k]) / (m * DT)) for k in range(0, N - m, m)]


D1, D10 = diffs(1), diffs(10)
_r = [v + G_MODEL * t for t, v in D10]
assert max(abs(x) for x in _r) < 0.1

ALT = ("A graph of velocity against time from 0 to 0.5 seconds. A straight line falls from 0 to about minus 4.9 "
       "metres per second. About 120 grey points scatter around it by a few tenths of a metre per second. Twelve "
       "dark points lie on the line.")


@figure("m1-01-numeric-derivative-noise", size=(WIDE, 2.5), alt=ALT)
def noise(c):
    f = Frame(c, (0, 0.53), (-6.2, 1.2), (0, 0, 9.0, 4.4))
    f.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-6, -4, -2],
           xticklabels=["0.1", "0.2", "0.3", "0.4", "0.5"], xat=0.0)
    for t, v in D1:
        c.point(f(t, v), color="muted", r=1.0)
    c.path([f(0, 0), f(0.5, -G_MODEL * 0.5)], color="accent", width=style.CTRL)
    for t, v in D10:
        c.point(f(t, v), color="ink", r=1.7)
