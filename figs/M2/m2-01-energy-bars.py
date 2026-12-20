"""M2, Chapter 1, fig:sho-energy-bars. Eight moments of one period, with the kinetic and the potential energy.

The block is at x = A cos(2 pi j/8) at t = jT/8, j = 0..7. Under each drawing two bars: K = E sin^2 and U = E cos^2
(@eq:sho-energy), with the total E dashed. K + U = E at each moment (assert).
"""

import math

from _m2_01 import BODY, KIN, POT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 8
A = 0.30                  # the amplitude in units of the drawing
L0 = 0.90                 # the length of the relaxed spring
STEP = 2.05
TIMES = ["0", "T/8", "T/4", "3T/8", "T/2", "5T/8", "3T/4", "7T/8"]
for j in range(N):
    u = 2 * math.pi * j / N
    assert abs(math.sin(u) ** 2 + math.cos(u) ** 2 - 1) < 1e-12

ALT = ("Eight small drawings in a row, an eighth of a period apart, from t = 0 to 7T over 8. Each shows a block on a "
       "spring fixed to a wall, with a dashed line at the relaxed position, and under it two bars labelled K and U "
       "with a dashed line for the total. At t = 0 the block is out at the right end, K is zero and U is full. At T "
       "over 8 it is moving in, and the two bars are equal. At T over 4 it is at the dashed line, K is full and U is "
       "zero. At 3T over 8 the bars are equal again, at T over 2 the block is at the left end with U full, and the "
       "pattern repeats back to the start. The total is the same in all eight.")


@figure("m2-01-energy-bars", size=(FULL, 1.7), alt=ALT)
def bars(c):
    for j in range(N):
        x0 = j * STEP
        u = 2 * math.pi * j / N
        x = A * math.cos(u)
        c.segment((x0, 0.95), (x0, 1.55), color="ink", width=ph.PART)
        for k in range(4):
            c.segment((x0, 1.0 + 0.15 * k), (x0 - 0.1, 0.92 + 0.15 * k), color="ink", width=style.CTRL)
        c.segment((x0 + L0 + 0.15, 0.85), (x0 + L0 + 0.15, 1.7), color="muted", width=style.CONSTR, dash="dashed")
        ph.spring(c, (x0, 1.25), (x0 + L0 + x, 1.25), coils=5, width=0.16, lead=0.05)
        ph.block(c, (x0 + L0 + x + 0.15, 1.25), 0.3, 0.3, fill="ink")
        c.segment((x0 - 0.1, 1.08), (x0 + 1.6, 1.08), color="ink", width=style.CTRL)
        c.label((x0 + 0.75, 1.7), TIMES[j], pos="above", size="footnotesize", gap=2)
        ph.energy_bars(c, (x0 + 0.45, -0.6), [math.sin(u) ** 2, math.cos(u) ** 2],
                       labels=["K", "U"], colors=[KIN, POT], scale=1.3, w=0.25, gap=0.12,
                       total=1.0)
