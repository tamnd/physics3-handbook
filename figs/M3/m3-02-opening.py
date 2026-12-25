"""M3, Chapter 2, fig:lag-opening. The double pendulum of two equal rulers of 0.30 m, computed from @eq:lag-rulers
with _m3_02.rulers_run, not filmed. (a) Let go from rest at theta_1 = 10 and theta_2 = 15 degrees: the rulers at eight
equal steps over 1.28 s, the period of the slow mode, light grey, with the last one in ink, and the path of the lower
end over 3 s. (b) Let go from rest with both rulers at 90 degrees: the rulers at the start, and the path of the lower
end over 6 s."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style, tint

ALT = ("Two panels. (a) A double pendulum of two rulers hangs from a nail, tilted a little to one side. Light grey "
       "copies show it at equal steps of time, swinging to the other side and back. The lower end traces a narrow "
       "band. (b) The same pendulum is drawn with both rulers level with the nail, to the right. The path of the "
       "lower end loops and crosses itself many times, inside a circle of twice the length of a ruler about the nail.")

TC, YC = k.rulers_run(math.radians(10), math.radians(15), 3.0)
TW, YW = k.rulers_run(math.radians(90), math.radians(90), 6.0)
assert max(abs(k.rulers_energy(y) - k.rulers_energy(YW[0])) for y in YW) < 1e-8

LA = 1.8                             # panel (a) is drawn larger than (b), as the small swing needs it


def path_of_end(ys, length=1.0):
    return np.array([k.joints(y[0], y[1], length)[2] for y in ys])


@figure("m3-02-opening", size=(FULL, 2.6), panels=2, alt=ALT)
def opening(a, b):
    a.view(-2.2, 2.2, -3.9, 0.5)
    b.view(-2.2, 2.2, -2.2, 2.2)
    for cv in (a, b):
        cv.segment((-0.35, 0.0), (0.35, 0.0), color="ink", width=style.CTRL)
    a.curve(path_of_end(YC, LA), color="accent", width=style.VECTOR)
    step = 1.284 / 8
    for j in range(8):
        i = int(round(j * step / (TC[1] - TC[0])))
        k.rulers(a, YC[i, 0], YC[i, 1], LA, fill=tint("ink", 0.93), color=tint("ink", 0.6), width=style.CONSTR)
    i = int(round(8 * step / (TC[1] - TC[0])))
    k.rulers(a, YC[i, 0], YC[i, 1], LA)
    a.caption = "a small start"

    b.circle((0.0, 0.0), 2.0, color="light", width=style.GRID, dash="dashed")
    b.curve(path_of_end(YW), color="accent", width=style.CONSTR)
    k.rulers(b, YW[0, 0], YW[0, 1])
    b.caption = "both rulers at $90^\\circ$"
