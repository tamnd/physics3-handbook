"""M1, Chapter 6, fig:work-sign. The sign of the work of a force: the angle between the force and the displacement is
40, 90 and 140 degrees, so W = F |dr| cos(theta) is positive, zero and negative."""

import math

from _m1_06 import box, force, ground

from phb.figlib import FULL, figure, style

ANGLES = (40, 90, 140)
SIGNS = (r"W > 0", r"W = 0", r"W < 0")
assert [math.cos(math.radians(a)) > 1e-9 for a in ANGLES] == [True, False, False]

ALT = ("Three blocks on a floor, each with a displacement arrow to the right. In the first a force points up and to "
       "the right; the work is positive. In the second the force points straight up; the work is zero. In the third "
       "the force points up and to the left; the work is negative.")


@figure("m1-06-work-sign", size=(FULL, 1.6), alt=ALT)
def signs(c):
    for k, (a, s) in enumerate(zip(ANGLES, SIGNS)):
        x0 = 4.2 * k
        ground(c, x0 - 0.2, x0 + 3.4, 0.0)
        ctr = box(c, x0 + 1.4, 0.0, 0.9, 0.6)
        t = math.radians(a)
        force(c, ctr, (1.3 * math.cos(t), 1.3 * math.sin(t)), r"\mathbf{F}", pos="above")
        c.segment(ctr, (ctr[0] + 1.1, ctr[1]), color="muted", width=style.CONSTR, dash="dashed")
        c.angle(ctr, (ctr[0] + 1, ctr[1]), (ctr[0] + math.cos(t), ctr[1] + math.sin(t)), r"\theta", r=12)
        c.arrow((x0 + 0.6, -0.45), (x0 + 2.6, -0.45), label=r"\Delta\mathbf{r}", pos="right")
        c.label((x0 + 1.6, -0.8), s, pos="below")
        c.text((x0 - 0.2, 2.2), f"({'abc'[k]})", pos="right")
