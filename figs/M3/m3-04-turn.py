"""M3, Chapter 4, fig:noe-turn. Three bodies joined by springs (grey), turned by a small angle epsilon (drawn as 15
degrees) about an axis through O out of the page (ink). Each body moves on an arc about O. Not to scale."""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

P = [np.array(p) for p in ((1.2, 0.1), (0.5, 1.0), (-0.5, 0.55))]
EPS = math.radians(15.0)
ROT = np.array([[math.cos(EPS), -math.sin(EPS)], [math.sin(EPS), math.cos(EPS)]])
RB = 0.11
ALT = ("A point O with a small circle and dot, the axis out of the page. Three balls joined by springs, drawn in "
       "grey, with thin lines from O to each. The same three balls and springs drawn in black, turned a little "
       "counterclockwise about O. Short curved arrows just outside the balls show each ball moving on a circle about O.")


def system(a, q, color, fill):
    for i, j in ((0, 1), (1, 2), (2, 0)):
        u = (q[j] - q[i]) / np.linalg.norm(q[j] - q[i])
        ph.spring(a, q[i] + RB * u, q[j] - RB * u, coils=5, width=0.1, color=color)
    for p in q:
        ph.ball(a, p, r=RB, color=color, fill=fill, k=0.75)


@figure("m3-04-turn", size=(3.0, 2.3), alt=ALT)
def turn(a):
    Q = [ROT @ p for p in P]
    for p in P:
        a.segment((0, 0), p, color="muted", width=style.CONSTR, dash="dotted")
    system(a, P, "muted", "muted")
    system(a, Q, "ink", "series1")
    for p in P:
        r, t = np.linalg.norm(p), math.degrees(math.atan2(p[1], p[0]))
        a.arc((0, 0), r + RB + 0.06, t, t + 15, color="series2", width=style.VECTOR, arrow="->")
    a.circle((0, 0), 0.07, color="ink", width=style.CTRL, fill="white")
    a.point((0, 0), color="ink", r=1.0)
    a.label((0, 0), "O", pos="below", gap=6)
    a.label((0, 0), r"\mathbf{n}", pos="left", gap=6)
    r0, t0 = np.linalg.norm(P[0]), math.atan2(P[0][1], P[0][0]) + EPS / 2
    a.label((r0 + RB + 0.06) * np.array([math.cos(t0), math.sin(t0)]), r"\varepsilon", pos="right", gap=3,
            color="series2")
