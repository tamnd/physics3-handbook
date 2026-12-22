"""B1, Chapter 1, fig:kck-spiral. The path from above of a football on an ideal level path, with drag and a fixed
spin, so that C_L grows as the ball slows (C_L = C_L0 v0/v, the model of Dupeux et al. 2010). The direction of the
velocity turns by theta(s) = (L_D/R_k)(e^{s/L_D} - 1), eq:kck-spiral, with L_D = R_k = 75.4 m. The dashed curve is
the circle of radius R_k of a constant C_L. The dots mark s = 25 m and s = 35 m. Gravity is left out: the path is the
ideal spiral, not a real kick, which lands long before the spiral closes. The asserts check the angles of the text."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, area, drag_length, RHO  # noqa: E402

from phb.figlib import figure  # noqa: E402

M, D, CD, _ = BALLS["football"]
LD = drag_length(M, D, CD)
R0 = 2 * M / (RHO * 0.25 * area(D))
assert abs(LD - 75.4) < 0.05 and abs(R0 - LD) < 1e-9


def theta(s):
    return LD / R0 * (math.exp(s / LD) - 1)


assert abs(theta(25) - 0.393) < 5e-4 and abs(25 / R0 - 0.332) < 5e-4
assert abs(theta(35) - 0.591) < 5e-4 and abs(35 / R0 - 0.464) < 5e-4
S_MAX, N = 2.6 * LD, 6000
PTS, x, y = [(0.0, 0.0)], 0.0, 0.0
MARK = {}
for k in range(N):
    s = (k + 0.5) * S_MAX / N
    x += math.cos(theta(s)) * S_MAX / N
    y += math.sin(theta(s)) * S_MAX / N
    PTS.append((x, y))
    for sm in (25.0, 35.0):
        if sm not in MARK and (k + 1) * S_MAX / N >= sm:
            MARK[sm] = (x, y)
CIRCLE = [(R0 * math.sin(t), R0 * (1 - math.cos(t))) for t in [k * 0.5 * math.pi / 200 for k in range(201)]]
XS, YS = [p[0] for p in PTS], [p[1] for p in PTS]
assert 50 < max(XS) < 52 and 63 < max(YS) < 64.5 and min(XS) >= 0 and min(YS) >= 0

ALT = ("A view from above, with the x axis marked at 25, 50 and 75 metres. A dashed quarter circle of radius about "
       "75 metres starts at the origin going to the right and curves up to the left. A solid curve starts on it, "
       "curves faster, turns up and back to the left, and winds inward to a point inside the circle, a spiral of "
       "more than one turn. Two dots on the spiral mark 25 and 35 metres from the start, where the two curves are "
       "still close. An arrow below the start points to the right, the first velocity.")


@figure("b1-01-spiral", size=(3.4, 3.4), alt=ALT)
def spiral(c):
    c.curve(CIRCLE, color="muted", dash="dashed")
    c.curve(PTS, color="accent")
    for sm, p in MARK.items():
        c.point(p, color="ink")
        c.label(p, rf"s = {sm:.0f}\ \mathrm{{m}}", pos="below right" if sm < 30 else "right")
    c.arrow((0, -8), (20, -8), color="ink", label=r"\vec v_0", pos="below")
    c.segment((-5, 0), (85, 0), color="light", width=0.4)
    c.segment((0, -5), (0, 82), color="light", width=0.4)
    for t in (25, 50, 75):
        c.tick((t, 0), (0, 1), color="muted")
        c.label((t, 0), rf"{t}\ \mathrm{{m}}", pos="below")
    c.label((85, 0), "x", pos="right")
    c.label((0, 82), "y", pos="above")
    c.view(-12, 92, -18, 86)
