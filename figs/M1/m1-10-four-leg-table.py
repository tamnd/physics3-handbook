"""M1, Chapter 10, fig:four-leg-table. A square table with a load W at its centre, from above, with the force of each
leg. (a) W/4 on each leg. (b) W/2 on two opposite legs and 0 on the other two. The program checks that both sets satisfy
the three equations: the sum of the vertical forces and the torques about the two horizontal axes through the centre.
The area of each disc is in proportion to the force of the leg."""

import math

from _m1_10 import NORMAL, cg_mark

from phb.figlib import WIDE, figure, style, tint

LEGS = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
SETS = {"(a)": [0.25, 0.25, 0.25, 0.25], "(b)": [0.5, 0.0, 0.5, 0.0]}
for fs in SETS.values():
    assert abs(sum(fs) - 1) < 1e-12                                    # the forces hold W
    assert abs(sum(f * x for f, (x, _) in zip(fs, LEGS))) < 1e-12      # no torque about the y axis
    assert abs(sum(f * y for f, (_, y) in zip(fs, LEGS))) < 1e-12      # no torque about the x axis
LABEL = {0.25: "W/4", 0.5: "W/2", 0.0: "0"}

ALT = ("Two square tables seen from above, with a leg at each corner and the load W at the centre. (a) A disc at each "
       "leg, all of the same size, each marked W/4. (b) Large discs at two opposite corners, marked W/2, and no disc "
       "at the other two corners, marked 0.")


@figure("m1-10-four-leg-table", size=(WIDE, 2.0), alt=ALT)
def table(c):
    a = 0.65
    for i, (name, fs) in enumerate(SETS.items()):
        x0 = 2.3 * i
        c.polygon([(x0 - a, -a), (x0 + a, -a), (x0 + a, a), (x0 - a, a)], fill=tint("ink", 0.93), color="ink",
                  width=style.VECTOR)
        cg_mark(c, (x0, 0.0), r=0.06)
        c.label((x0, 0.0), "W", pos="above", gap=6)
        for f, (sx, sy) in zip(fs, LEGS):
            p = (x0 + sx * a, sy * a)
            if f > 0:
                c.circle(p, 0.22 * math.sqrt(f / 0.5), color=NORMAL, width=style.VECTOR, fill=tint(NORMAL, 0.6))
            else:
                c.circle(p, 0.03, color="ink", width=style.VECTOR, fill="white")
            c.label(p, LABEL[f], pos="above right" if sy > 0 else "below right",
                    gap={0.25: 10, 0.5: 15, 0.0: 6}[f])
        c.text((x0, -1.2), name, pos="center")
