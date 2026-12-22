"""B1, Chapter 1, fig:kck-opening. A free kick seen from above, computed by RK4 with drag and the Magnus force.

The ball starts 25 m in front of the goal line at 25 m/s, with C_D = C_L = 0.25 and spin about a vertical axis, against
the turn of the hands of a clock seen from above, so the Magnus force points to the left of the motion. x is toward the
goal line and y to the left of the kicker (up on the page). The kick is aimed outside the right post (y = -3.66 m); the
program finds the aim and the elevation that put the ball 0.9 m inside the right post at a height of 1.8 m. A ball
with no spin keeps to the dashed line of the aim (seen from above) and misses. The wall stands 9.15 m from the ball.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, path3  # noqa: E402

from phb.figlib import figure, tint  # noqa: E402

M, D, CD, _ = BALLS["football"]
V0, CL, XG, WALL, POST = 25.0, 0.25, 25.0, 9.15, 3.66
Y_END, Z_END = -(POST - 0.9), 1.8


def end(azim, elev):
    p, _ = path3(V0, elev, azim, M, D, CD, CL, (0, 0, 1), dt=2e-3, x_stop=XG)
    return p


azim, elev = -16.0, 19.5
for _ in range(8):                      # Newton steps on the two angles with a numerical Jacobian
    p = end(azim, elev)[-1]
    r = (p[1] - Y_END, p[2] - Z_END)
    pa, pe = end(azim + 0.01, elev)[-1], end(azim, elev + 0.01)[-1]
    j = [[(pa[1] - p[1]) / 0.01, (pe[1] - p[1]) / 0.01], [(pa[2] - p[2]) / 0.01, (pe[2] - p[2]) / 0.01]]
    det = j[0][0] * j[1][1] - j[0][1] * j[1][0]
    azim -= (r[0] * j[1][1] - r[1] * j[0][1]) / det
    elev -= (-r[0] * j[1][0] + r[1] * j[0][0]) / det
PTS = end(azim, elev)
assert abs(PTS[-1][1] - Y_END) < 0.01 and abs(PTS[-1][2] - Z_END) < 0.01
Y_AIM = XG * math.tan(math.radians(azim))            # where the dashed line of the aim meets the goal line
assert Y_AIM < -POST                                  # the aim is outside the right post
Y_WALL = float(PTS[min(range(len(PTS)), key=lambda i: abs(PTS[i][0] - WALL))][1])
WALL_Y = (Y_WALL + 0.45, Y_WALL + 0.45 + 4 * 0.5)    # four players, 0.5 m each, the first 0.45 m from the path
assert WALL_Y[0] > Y_WALL and WALL_Y[0] < 0 < WALL_Y[1]   # the wall covers the straight line to the middle of the goal

ALT = ("A view from above of a free kick. A ball at the left starts 25 metres from a goal at the right. A dashed straight "
       "line goes from the ball to a point outside the lower post. A row of four players stands 9.15 metres from the "
       "ball. The solid path of the ball passes close below the row of players and bends upward into the goal, inside "
       "the lower post.")


@figure("b1-01-opening", size=(5.2, 2.9), alt=ALT)
def opening(c):
    s = 0.2                                            # inches of the drawing for each metre
    def P(x, y):
        return (s * x, s * y)
    # the goal line, the goal and its net
    c.segment(P(XG, -9.0), P(XG, POST), color="muted")
    c.polygon([P(XG, -POST), P(XG + 1.5, -POST), P(XG + 1.5, POST), P(XG, POST)], color="ink", fill=tint("muted", 0.9))
    c.text(P(XG + 1.5, POST + 0.2), "goal", pos="above left")
    # the wall of four players
    for k in range(4):
        c.circle(P(WALL, WALL_Y[0] + 0.25 + 0.5 * k), 0.25 * s, color="ink", fill=tint("muted", 0.7))
    c.text(P(WALL, WALL_Y[1] + 0.3), "wall", pos="above")
    # the aim and the path
    c.segment(P(0, 0), P(XG, Y_AIM), color="muted", dash="dashed")
    c.text(P(20, 20 * Y_AIM / XG), "aim", pos="below left")
    c.curve([P(x, y) for x, y, _ in PTS], color="accent")
    c.circle(P(0, 0), 0.06, color="ink", fill="white")
    c.text(P(0, -0.5), "ball", pos="below")
    # the distances
    c.path([P(0, 3.2), P(WALL, 3.2)], color="muted", width=0.4, arrow="<->")
    c.label(P(WALL / 2, 3.2), r"9.15\ \mathrm{m}", pos="above")
    c.path([P(0, -9.0), P(XG, -9.0)], color="muted", width=0.4, arrow="<->")
    c.label(P(XG / 2, -9.0), r"25\ \mathrm{m}", pos="below")
