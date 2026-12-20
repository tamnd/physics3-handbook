"""M2, Chapter 12, fig:itf-exr-stage (problem exr:itf-stage-seat). Two speakers at the two sides of a stage, 8.0 m
apart, driven in phase with the same signal. A seat is 20 m in front of the stage and 3.0 m to one side of the middle
line, on the side of the speaker L. Seen from above, not to scale across the stage (the drawing is to scale). The
distances: r_L = sqrt(20^2 + 1.0^2) = 20.025 m and r_R = sqrt(20^2 + 7.0^2) = 21.190 m."""

import math

from phb.figlib import TEXT_WIDTH, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A plan of a hall seen from above. A stage runs along the left side, with a speaker L near its top end and a "
       "speaker R near its bottom end, 8.0 metres apart. A seat sits 20 metres to the right of the stage and 3.0 "
       "metres above the middle line of the hall. Two straight lines join the seat to the two speakers. A dashed "
       "line marks the middle line.")

D, X, Y = 8.0, 20.0, 3.0
L, R, S = (0.0, D / 2), (0.0, -D / 2), (X, Y)
rL, rR = math.dist(L, S), math.dist(R, S)
assert abs(rL - 20.025) < 5e-4 and abs(rR - 21.190) < 5e-4


@figure("m2-12-exr-stage", size=(0.8 * TEXT_WIDTH, 1.85), alt=ALT)
def stage(c):
    c.path([(-2.2, -6.0), (0.0, -6.0), (0.0, 6.0), (-2.2, 6.0)], closed=True, color="muted", width=style.CONSTR,
           fill=tint("muted", 0.85))
    c.text((-1.1, 6.0), "stage", pos="above")
    c.path([(0, 0), (22.5, 0)], color="muted", width=style.CONSTR, dash="dashed")
    for p, name, side in ((L, "L", "above right"), (R, "R", "below right")):
        c.path([p, S], color="ink", width=style.VECTOR)
        c.point(p, name, pos=side, r=2.6)
    c.point(S, color="accent", r=2.6)
    c.text(S, "seat", pos="above", color="accent")
    c.label(((L[0] + S[0]) / 2, (L[1] + S[1]) / 2), "r_L", pos="above", gap=3)
    c.label(((R[0] + S[0]) / 2, (R[1] + S[1]) / 2), "r_R", pos="below right", gap=3)
    ph.dimension(c, L, R, "8.0\\ \\mathrm{m}", offset=-3.2)
    ph.dimension(c, (0, -6.0), (X, -6.0), "20\\ \\mathrm{m}", offset=-1.0)
    ph.dimension(c, (X, 0), S, "3.0\\ \\mathrm{m}", offset=-1.4)
    c.view(-7.0, 26.0, -8.6, 7.8)
