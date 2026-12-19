"""M1, Chapter 8, fig:rolling-race-opening. Four bodies of the same radius roll from rest down four equal boards of
1.0 m at 10 degrees: a full can of soup, a solid ball, an empty can and a thin ring. Faint copies show each body every
0.2 s; the dark copy shows where each one is when the full can reaches the end of its board. The times on the right
come from t = sqrt(2 L (1 + beta) / (g sin theta)), with beta = I / (M R^2) from _m1_08.py."""

import math

from _m1_08 import ANGLE, BETA, L_BOARD, RACER_KIND, RACERS, accel, race_time, slope_ground, wheel

from phb.figlib import FULL, figure, style

ALT = ("Four parallel boards slope down to the right, one above the other. On each a round body rolls from the top "
       "left: a full can, a solid ball, an empty can and a ring. Faint copies mark each body every 0.2 s. When the "
       "full can reaches the bottom end, the ball is close behind it, the empty can is further back, and the ring is "
       "last. The time of each racer to the end is written at the right: 1.13, 1.28, 1.48 and 1.53 s.")

S = 5.6           # drawing units for the 1.0 m board
R = 0.2           # the drawn radius of each body
GAP = 1.0         # the vertical step between the boards
T_END = race_time(BETA["full can"])
assert [round(race_time(BETA[k]), 2) for k in RACERS] == [1.13, 1.28, 1.48, 1.53]


@figure("m1-08-opening-rolling-race", size=(FULL, 3.0), alt=ALT)
def race(c):
    a = math.radians(ANGLE)
    ux, uy = math.cos(a), -math.sin(a)
    nx, ny = math.sin(a), math.cos(a)          # the normal of the board, away from it
    for i, name in enumerate(RACERS):
        y0 = -GAP * i
        p, q = (0.0, y0), (S * ux, y0 + S * uy)
        slope_ground(c, p, q)
        c.text((-0.2, y0 + 0.05), name, pos="left")
        steps = [0.2 * k for k in range(int(T_END / 0.2) + 1)]
        for t in steps:
            s = 0.5 * accel(BETA[name]) * t * t / L_BOARD * S
            ctr = (p[0] + s * ux + R * nx, p[1] + s * uy + R * ny)
            c.circle(ctr, R, color="light", width=style.CONSTR)
        s = 0.5 * accel(BETA[name]) * T_END ** 2 / L_BOARD * S
        ctr = (p[0] + s * ux + R * nx, p[1] + s * uy + R * ny)
        c.segment((q[0], q[1]), (q[0], q[1] + 0.45), color="muted", width=style.CTRL)
        wheel(c, ctr, R, kind=RACER_KIND[name])
        c.label((q[0] + R * (1 + nx) + 0.1, q[1] + 0.25), f"{race_time(BETA[name]):.2f}" + r"\ \mathrm{s}", pos="right")
    c.text((S * ux + 0.15, 0.55), "time to the end", pos="right", color="mutedtext")
