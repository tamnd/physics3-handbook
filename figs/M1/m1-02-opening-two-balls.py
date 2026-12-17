"""M1, Chapter 2, fig:opening-two-balls.

A strobe picture of two balls that leave the edge of a table 0.80 m high at the same instant: one is thrown
horizontally at 2.0 m/s, the other is dropped. The frames are 0.05 s apart, as in a video at 20 frames per second.
The program checks that both balls are at the same height in each frame and that the thrown ball lands at
x = v0 sqrt(2h/g) = 0.81 m after 0.40 s.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, ball, ground, table  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

H, V0, DT = 0.80, 2.0, 0.05
TF = math.sqrt(2 * H / G)
assert abs(TF - 0.4039) < 1e-3 and abs(V0 * TF - 0.808) < 1e-3
R = 0.022


ALT = ("Two strobe sequences start at the edge of a table 0.80 m high. The dropped ball falls straight down; the "
       "thrown ball moves to the right on a curve. In each frame the two balls are at the same height, and both reach "
       "the floor in the ninth frame, the thrown one about 0.81 m from the table.")


@figure("m1-02-opening-two-balls", size=(FULL, 2.9), alt=ALT)
def opening(c):
    xd = -0.53                       # the dropped ball falls beside the left end of the table
    for y in [0.1 * k for k in range(1, 9)]:
        c.segment((-0.62, y), (1.0, y), color="light", width=0.4)
    ground(c, -0.66, 1.05, step=0.05)
    table(c, -0.45, 0.0, H)
    n = int(TF / DT + 1e-9)
    assert n == 8
    for k in range(n + 1):
        t = k * DT
        y = H - 0.5 * G * t * t
        ball(c, (xd, y + R), R, color="muted", k=0.75)
        ball(c, (V0 * t, y + R), R, color="accent", k=0.5)
    c.helper((V0 * TF, 0), (V0 * TF, -0.07))
    c.helper((0, 0), (0, -0.07))
    c.arrow((0, -0.06), (V0 * TF, -0.06), color="ink", width=0.5, both=True)
    c.label((V0 * TF / 2, -0.06), r"0.81\ \mathrm{m}", pos="below")
    c.arrow((0.98, 0), (0.98, H), color="ink", width=0.5, both=True)
    c.label((0.98, H / 2), r"0.80\ \mathrm{m}", pos="right")
    c.vector((0.03, H + 0.08), (0.2, 0), color="accent", label=r"\mathbf{v}_0", pos="above")
