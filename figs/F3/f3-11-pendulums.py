"""F3, Chapter 11, fig:eig-pendulums. Two pendulums joined by a weak spring.

Two pivots 2.0 apart (units of the drawing) on a ceiling; strings of length L = 2.4 tilted by 8 degrees to the right
for the first bob and 4 degrees for the second, so that the bobs are shifted by x1 = L sin 8 = 0.334 and
x2 = L sin 4 = 0.167 (asserted). The spring k_c (accent) joins the bobs. The rest lines are dashed, and arrows from them
give x1 and x2.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, D, RB = 2.4, 2.0, 0.17
TILT = (8.0, 4.0)
PIV = [np.array([0.0, 0.0]), np.array([D, 0.0])]
BOB = [PIV[i] + L * np.array([math.sin(math.radians(TILT[i])), -math.cos(math.radians(TILT[i]))]) for i in range(2)]
SHIFT = [BOB[i][0] - PIV[i][0] for i in range(2)]
assert round(SHIFT[0], 3) == 0.334 and round(SHIFT[1], 3) == 0.167

ALT = ("Two pendulums hang from a ceiling side by side, each a string of length L with a bob of mass m. Both lean a "
       "little to the right of their dashed rest lines. A weak spring k c in the accent colour joins the two bobs. "
       "Arrows under the bobs from the rest lines give the shifts x1 and x2.")


@figure("f3-11-pendulums", size=(4.2, 2.4), alt=ALT)
def pendulums(c):
    ph.ceiling(c, -0.7, D + 0.7, 0.0)
    for i in range(2):
        c.path([PIV[i], PIV[i] + (0, -L - 0.25)], color="muted", width=style.CONSTR, dash="dashed")
        c.path([PIV[i], BOB[i]], color="ink", width=style.VECTOR)
        ph.ball(c, BOB[i], r=RB, label="m")
        y = BOB[i][1] - RB - 0.22
        c.arrow((PIV[i][0], y), (BOB[i][0], y), color="ink", width=style.VECTOR)
        c.label((PIV[i][0] + SHIFT[i] / 2, y), f"x_{i + 1}", pos="below", gap=3)
    c.label(PIV[0] + 0.55 * (BOB[0] - PIV[0]), "L", pos="left", gap=3)
    u = (BOB[1] - BOB[0]) / np.linalg.norm(BOB[1] - BOB[0])
    ph.spring(c, BOB[0] + RB * u, BOB[1] - RB * u, coils=6, width=0.16, color="accent", label=r"k_\mathrm{c}")
