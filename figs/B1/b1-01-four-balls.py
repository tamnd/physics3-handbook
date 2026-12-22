"""B1, Chapter 1, fig:kck-four-balls. The weight and the drag on the four balls of the table at the speeds of their
games. Each weight arrow has the same length; each drag arrow is (v/v_t)^2 times as long, since F_D/mg = (v/v_t)^2.
The ratios are computed from the masses, diameters, drag coefficients and speeds of _b1_01.BALLS."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, terminal_speed  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NAMES = {"shot": "shot", "football": "football", "ping-pong": "ping-pong ball", "beach": "beach ball"}
RATIO = {k: (v / terminal_speed(m, d, cd)) ** 2 for k, (m, d, cd, v) in BALLS.items()}
assert abs(RATIO["shot"] - 0.0081) < 2e-4 and abs(RATIO["football"] - 0.845) < 3e-3
assert abs(RATIO["ping-pong"] - 1.42) < 0.01 and abs(RATIO["beach"] - 2.46) < 0.01

LW, RB = 0.42, 0.13          # inches: the length of each weight arrow, the radius of each ball

ALT = ("Four balls in a row: a shot, a football, a ping-pong ball and a beach ball, each with a weight arrow down of "
       "the same length and a drag arrow to the left. The drag arrow of the shot is too short to see. That of the "
       "football is a little shorter than its weight arrow, that of the ping-pong ball about one and a half times as "
       "long, and that of the beach ball about two and a half times as long.")


@figure("b1-01-four-balls", size=(FULL, 1.5), alt=ALT)
def four_balls(c):
    x = 0.25
    for k in ("shot", "football", "ping-pong", "beach"):
        r = RATIO[k]
        x += RB + r * LW + 0.05
        ph.ball(c, (x, 0), RB)
        ph.force(c, (x, -RB), (0, -LW), "m g", kind="weight", pos="right")
        if r * LW > 0.03:
            ph.force(c, (x - RB, 0), (-r * LW, 0), r"F_\mathrm{D}", kind="drag", pos="above")
        c.text((x, -RB - LW - 0.1), NAMES[k], pos="below")
        c.label((x, RB + 0.12), rf"(v/v_t)^2 = {r:.2g}" if r < 0.1 else rf"(v/v_t)^2 = {r:.2f}", pos="above")
        x += RB + 0.62
