"""S15, Chapter 11, fig:moi-race (sec:moi-rolling), the still of the moving figure moi-race. The four bodies of the
opening race from rest down a board 1.5 m long at 10 degrees (RACE_* and BRD_* of _s15_11b.py), drawn as four level
lanes, one for each body, at the moment the full can (I/(m r^2) about 0.04) reaches the bottom, after 1.35 s. Then the
ball (0.4) has rolled 1.11 m, the empty can (0.9) 0.82 m and the ring (1) 0.78 m, by eq:moi-slope-a. Each body is
drawn with its centre above its distance along the board, on a scale of distance from 0 to 1.5 m under the lanes,
with a dashed start line and a finish line. A small sketch at the right shows the board at 10 degrees. The start
numbers of moi-race are RACE_K, BRD_L and BRD_TH.
"""

import numpy as np

from _s15_11b import BRD_L, BRD_TH, RACE_D, RACE_NAMES, body

from phb.figlib import figure, style

assert [f"{d:.2f}" for d in RACE_D] == ["1.50", "1.11", "0.82", "0.78"] and (BRD_L, BRD_TH) == (1.5, 10.0)

K = 2.0                       # units of the drawing for each metre along the board
RB = 0.13                     # the radius of each body in the drawing
DY = 0.42                     # the distance between the lanes
LANES = [DY * (3 - i) for i in range(4)]  # the full can on top

ALT = ("Four level lanes, one above the other, headed on the left full can, ball, empty can and ring. A dashed "
       "start line crosses the lanes on the left and a finish line on the right. Under the lanes, a scale of "
       "distance runs from 0 to 1.5 m. The full can sits at the finish line. The ball is at 1.11 m, about three "
       "quarters of the way. The empty can is at 0.82 m and the ring at 0.78 m, close together, a little past the "
       "middle. At the right, a small sketch shows the board as a slope at an angle marked 10 degrees.")


@figure("s15-11-race", size=(4.8, 1.95), alt=ALT)
def race(c):
    x1 = K * BRD_L
    for y, name, d in zip(LANES, RACE_NAMES, RACE_D):
        c.path([(0.0, y), (x1, y)], color="muted", width=style.CTRL)
        c.text((-0.2, y + RB), name, pos="left")
        body(c, name, (K * d, y + RB), RB)
        if d < BRD_L - 1e-9:
            c.label((K * d + RB, y + RB), rf"{d:.2f}\,\mathrm{{m}}", pos="right", gap=3)
    ytop = LANES[0] + 2 * RB + 0.1
    c.path([(0.0, -0.1), (0.0, ytop)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(x1, -0.1), (x1, ytop)], color="ink", width=style.CTRL)
    c.text((x1, ytop), "finish", pos="above")
    c.text((0.0, ytop), "start", pos="above")
    ya = -0.25
    c.path([(0.0, ya), (x1, ya)], color="ink", width=style.AXIS)
    for t, s in ((0.0, "0"), (0.5, "0.5"), (1.0, "1.0"), (1.5, r"1.5\,\mathrm{m}")):
        c.path([(K * t, ya), (K * t, ya - 0.05)], color="ink", width=style.AXIS)
        c.label((K * t, ya - 0.05), s, pos="below", gap=1)
    # the board at 10 degrees, a small sketch
    f = np.array([4.15, 0.25])
    b = 0.85
    t = np.tan(np.radians(BRD_TH))
    c.polygon([tuple(f), tuple(f + (-b, 0.0)), tuple(f + (-b, b * t))], fill="light", color="ink",
              width=style.CTRL)
    c.arc(tuple(f), 0.5, 180.0 - BRD_TH, 180.0, color="ink", width=style.CONSTR)
    c.label(tuple(f + (-0.38, 0.0)), r"10^\circ", pos="below", gap=2)
    th = np.radians(BRD_TH)
    down, normal = np.array([np.cos(th), -np.sin(th)]), np.array([np.sin(th), np.cos(th)])
    body(c, "full can", f + (-b, b * t) + 0.15 * down + 0.07 * normal, 0.07)  # resting on the slope
    c.view(-1.25, 4.3, -0.55, 2.05)
