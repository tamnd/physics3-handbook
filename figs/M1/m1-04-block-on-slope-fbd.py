"""M1, Chapter 4, fig:block-on-slope-fbd. A block at rest on a rough slope, and its free-body diagram.

Left: the block on the slope at 30 degrees with its three forces: the weight F_g from its centre, the normal force F_N
out of the slope and the static friction F_{f,s} up the slope, both at the face of contact. Right: the free-body diagram
with the axis x down the slope and the axis y out of it. The arrows are to scale for a block at rest: F_N = F_g cos 30
degrees and F_{f,s} = F_g sin 30 degrees.
"""

import math

from _m1_04 import FRICTION, NORMAL, WEIGHT, add, body_dot, force, mul, slope_block

from phb.figlib import WIDE, figure, style

TH = 30.0
S = 1.3

ALT = ("Left: a block on a slope that rises at the angle theta to the right. The weight points straight down from "
       "the centre of the block, the normal force points out of the slope, and the static friction points up the "
       "slope along the face of contact. Right: the same three forces drawn from one point, with an x axis down the "
       "slope and a y axis out of it.")


@figure("m1-04-block-on-slope-fbd", size=(WIDE, 2.2), panels=2, ratios=(1.4, 0.9), alt=ALT)
def slope_fbd(a, b):
    centre, p, u, n = slope_block(a, TH, base=4.2, s=2.4)
    cs, sn = math.cos(math.radians(TH)), math.sin(math.radians(TH))
    force(a, centre, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(a, add(p, mul(-0.25, u)), mul(S * cs, n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(a, add(p, mul(0.2, u), mul(0.05, n)), mul(S * sn, u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="below right")

    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, mul(S * cs, n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, o, mul(S * sn, u), "\\mathbf{F}_{f,s}", color=FRICTION, pos="right")
    q = (-1.0, -1.0)
    b.arrow(q, add(q, mul(-0.7, u)), color="muted", width=style.CTRL, label="x", pos="below")
    b.arrow(q, add(q, mul(0.7, n)), color="muted", width=style.CTRL, label="y", pos="left")
