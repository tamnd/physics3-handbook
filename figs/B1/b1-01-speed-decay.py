"""B1, Chapter 1, fig:kck-speed-decay. The speed on a level path as a fraction of the first speed, v/v0 =
exp(-x/L_D), for the four balls of the table, with the drag lengths L_D = 2m/(rho C_D A). The dashed line is 1/e."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, drag_length  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

L = {k: drag_length(m, d, cd) for k, (m, d, cd, _) in BALLS.items()}
assert abs(L["shot"] - 2140) < 5 and abs(L["football"] - 75.41) < 0.05
assert abs(L["ping-pong"] - 7.16) < 0.01 and abs(L["beach"] - 2.65) < 0.01
X1 = 20.0
SPEC = [("shot", "series1", "shot"), ("football", "series2", "football"), ("ping-pong", "series3", "ping-pong"),
        ("beach", "series4", "beach ball")]

ALT = ("A graph of the speed as a fraction of the first speed, from 0 to 1, against the distance in metres, from 0 "
       "to 20. The shot stays at 1. The football falls slowly to about 0.77. The ping-pong ball falls to about 0.06. "
       "The beach ball falls fastest, to near zero by 10 metres. A dashed horizontal line at 0.37 is the level one "
       "over e.")


@figure("b1-01-speed-decay", size=(4.6, 2.4), aspect="auto", alt=ALT)
def speed_decay(c):
    ph.plot_frame(c, 0, X1, 0, 1.05, x="x", xunit="m", y="v/v_0", xticks=[0, 5, 10, 15, 20],
                  yticks=[0, 0.25, 0.5, 0.75, 1])
    c.segment((0, math.exp(-1)), (X1, math.exp(-1)), color="muted", dash="dashed")
    c.label((X1, math.exp(-1)), "1/e", pos="right")
    for k, col, name in SPEC:
        pts = [(X1 * i / 200, math.exp(-X1 * i / 200 / L[k])) for i in range(201)]
        c.curve(pts, color=col)
        if k in ("shot", "football"):
            c.text(pts[-1], name, pos="right", color=col)
    xp = 6.0
    c.text((xp, math.exp(-xp / L["ping-pong"])), "ping-pong", pos="above right", color="series3")
    xb = 5.5
    c.text((xb, math.exp(-xb / L["beach"])), "beach ball", pos="above right", color="series4")
