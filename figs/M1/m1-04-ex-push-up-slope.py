"""M1, Chapter 4, fig:ex-push-up-slope. The worked example of a block pushed up a rough slope.

The block has mass 5.0 kg on a slope at 25 degrees with mu_k = 0.30, and a push of 40 N along the slope moves it up.
The free-body diagram, to scale (0.025 units for each newton): weight 49.05 N, normal force 44.45 N, kinetic friction
13.34 N down the slope, push 40 N up the slope. The acceleration is 1.19 m/s^2 up the slope.
"""

import math

from _m1_04 import FRICTION, G, NORMAL, PUSH, WEIGHT, add, body_dot, force, mul, polar, rot, slope_block

from phb.figlib import WIDE, figure, style

M, TH, MUK, F = 5.0, 25.0, 0.30, 40.0
FG = M * G
FN = FG * math.cos(math.radians(TH))
FK = MUK * FN
A = (F - FG * math.sin(math.radians(TH)) - FK) / M
assert abs(FN - 44.454) < 1e-3 and abs(FK - 13.336) < 1e-3 and abs(A - 1.187) < 1e-3
S = 0.025

ALT = ("Left: a block on a slope at 25 degrees, pushed up the slope by a force F; an arrow shows the velocity up the "
       "slope. Right: the free-body diagram with four forces: the push of 40 newtons up the slope, the kinetic "
       "friction of 13.3 newtons down the slope, the normal force of 44.5 newtons out of the slope, and the weight "
       "of 49.1 newtons straight down.")


@figure("m1-04-ex-push-up-slope", size=(WIDE, 2.3), panels=2, ratios=(1.3, 1.0), alt=ALT)
def push_up(a, b):
    centre, p, u, n = slope_block(a, TH, base=4.4, s=2.2)
    force(a, add(centre, mul(-1.5, u)), mul(0.9, u), "\\mathbf{F}", color=PUSH, pos="above left", at=0.3)
    a.arrow(add(centre, mul(0.9, n), mul(0.1, u)), add(centre, mul(0.9, n), mul(0.9, u)), color="ink",
            width=style.VECTOR, label="\\mathbf{v}", pos="above")

    o = (0, 0)
    body_dot(b, o)
    force(b, o, (0, -S * FG), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    force(b, o, mul(S * FN, n), "\\mathbf{F}_N", color=NORMAL, pos="left")
    force(b, o, mul(S * F, u), "\\mathbf{F}", color=PUSH, pos="right")
    force(b, o, mul(-S * FK, u), "\\mathbf{F}_{f,k}", color=FRICTION, pos="below")
