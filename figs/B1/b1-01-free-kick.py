"""B1, Chapter 1, fig:kck-free-kick. A free kick 25 m from the goal over a wall 9.15 m away, computed by RK4 with
the equations of motion of the text: a football (m = 0.43 kg, d = 0.22 m) kicked at 25 m/s with C_D = C_L = 0.25 and
spin about a vertical axis, against the same kick with no air. The ball centre starts at its radius, 0.11 m. The wall
is 2.0 m high, a model value for a wall of jumping players; the crossbar is 2.44 m high (IFAB Law 1). A kick clears
the wall if its centre passes 9.15 m at 2.11 m or more, and goes under the bar if its centre passes 25 m at 2.33 m or
less. The asserts check the windows of elevation of the text, with air and with no air."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, fly, kick_rhs, start  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M, D, CD, _ = BALLS["football"]
V0, Z0, WALL_X, GOAL_X, WALL_H, BAR_H = 25.0, 0.11, 9.15, 25.0, 2.0, 2.44
AIR = kick_rhs(M, D, CD, 0.25)
VAC = kick_rhs(M, D, 0.0, 0.0)


def z_at(p, x, i=2):
    """The value of part i of the path p where it passes x, or None if it lands first."""
    if p[-1, 0] < x:
        return None
    return float(np.interp(x, p[:, 0], p[:, i]))


def heights(f, el, h=2e-3):
    p = fly(f, start(V0, el, z0=Z0), h=h, x_stop=GOAL_X + 0.5)
    return z_at(p, WALL_X), z_at(p, GOAL_X)


def solve(g, lo, hi, n=30):
    """The elevation in [lo, hi] where the increasing function g crosses zero, by bisection."""
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
    return 0.5 * (lo + hi)


def window(f):
    """Both heights grow with the elevation: the window runs from the elevation that clears the wall to the
    elevation that reaches the bar."""
    return (solve(lambda el: heights(f, el)[0] - (WALL_H + D / 2), 10, 30, 12),
            solve(lambda el: heights(f, el)[1] - (BAR_H - D / 2), 10, 30, 12))


W_AIR, W_VAC = window(AIR), window(VAC)
assert abs(W_AIR[0] - 16.89) < 0.01 and abs(W_AIR[1] - 20.83) < 0.01, W_AIR
assert abs(W_VAC[0] - 16.53) < 0.01 and abs(W_VAC[1] - 16.86) < 0.01, W_VAC

EL = 19.0
P_AIR = fly(AIR, start(V0, EL, z0=Z0), h=1e-3, x_stop=GOAL_X + 2)
P_VAC = fly(VAC, start(V0, EL, z0=Z0), h=1e-3, x_stop=GOAL_X + 2)
ZG_AIR, ZG_VAC, YG = z_at(P_AIR, GOAL_X), z_at(P_VAC, GOAL_X), z_at(P_AIR, GOAL_X, 1)
assert abs(ZG_AIR - 1.59) < 0.03 and abs(ZG_VAC - 3.23) < 0.03 and abs(YG - 4.37) < 0.03, (ZG_AIR, ZG_VAC, YG)

ALT = ("Two graphs of a free kick. The left graph is a side view: the height in metres, from 0 to 4, against the "
       "distance in metres, from 0 to 27. A wall 2 metres high stands at 9.15 metres and a goal with its bar at 2.44 "
       "metres stands at 25 metres. A solid curve, with air, rises over the wall and dips to about 1.6 metres at "
       "the goal. A dashed curve, with no air, passes over the wall and over the bar at about 3.2 metres. The right "
       "graph is a top view: the sideways shift in metres, from 0 to 5, against the same distance. The solid curve "
       "bends to about 4.4 metres at the goal line; the dashed curve stays at zero.")


@figure("b1-01-free-kick", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def free_kick(a, b):
    ph.plot_frame(a, 0, 27, 0, 4, x="x", xunit="m", y="z", yunit="m", xticks=[0, 10, 20], yticks=[0, 1, 2, 3, 4])
    a.region([(WALL_X - 0.4, 0), (WALL_X + 0.4, 0), (WALL_X + 0.4, WALL_H), (WALL_X - 0.4, WALL_H)], color="muted")
    a.text((WALL_X, WALL_H), "wall", pos="above left")
    a.polyline([(GOAL_X, 0), (GOAL_X, BAR_H), (GOAL_X + 1.5, BAR_H)], color="ink", width=1.2)
    a.text((GOAL_X, BAR_H), "bar", pos="below left")
    a.curve([(p[0], p[2]) for p in P_AIR], color="series1")
    a.curve([(p[0], p[2]) for p in P_VAC], color="series2", dash="dashed")
    a.caption = "side view"
    ph.plot_frame(b, 0, 27, 0, 5, x="x", xunit="m", y="y", yunit="m", xticks=[0, 10, 20], yticks=[0, 1, 2, 3, 4, 5])
    for x in (WALL_X, GOAL_X):
        b.segment((x, 0), (x, 5), color="muted", width=0.5)
    b.text((GOAL_X, 5), "goal line", pos="above left")
    b.curve([(p[0], p[1]) for p in P_AIR], color="series1")
    b.curve([(0, 0), (27, 0)], color="series2", dash="dashed")
    b.label((14, 0), r"\text{no air}", pos="above", color="series2")
    b.label((15, float(np.interp(15, P_AIR[:, 0], P_AIR[:, 1]))), r"\text{air}", pos="above left", color="series1")
    b.caption = "top view"
