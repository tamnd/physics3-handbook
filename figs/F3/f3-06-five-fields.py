"""F3, Chapter 6, fig:dvc-five-fields. The five flows of the table of sec:dvc-examples.

(a) uniform, U = 1; (b) source v = c r with c = 0.6; (c) vortex with Gamma = 2 pi (speed 1/r); (d) rigid rotation
with Omega = 0.6; (e) shear v_x = a y with a = 0.6 (units of the drawing). Under each panel the signs of the divergence
and of the curl, from central differences at a point away from the axis (asserted against the table: 0 0, + 0, 0 0,
0 +, 0 -). Each panel has a dashed box and a paddle wheel; the wheel has an arrow of turning where the curl is not
zero: counterclockwise in (d), clockwise in (e).
"""

import math

import numpy as np
from _f3_06 import arrow_grid, box, curl2, div2, paddle, rigid, shear, source, turn, uniform, vortex

from phb.figlib import FULL, figure

FIELDS = (lambda x, y: uniform(x, y, 1.0), lambda x, y: source(x, y, 0.6), lambda x, y: vortex(x, y),
          lambda x, y: rigid(x, y, 0.6), lambda x, y: shear(x, y, 0.6))
SIGNS = (("0", "0"), ("+", "0"), ("0", "0"), ("0", "+"), ("0", "-"))


def sign(v):
    return "0" if abs(v) < 1e-6 else ("+" if v > 0 else "-")


for f, (d, c) in zip(FIELDS, SIGNS):
    assert (sign(div2(f, 0.7, -0.4)), sign(curl2(f, 0.7, -0.4))) == (d, c)

ALT = ("Five small square panels of arrows, each with a dashed box at the left and a paddle wheel at the right. "
       "(a) All arrows the same, to the right; divergence zero, curl zero. (b) Arrows away from the centre, longer "
       "farther out; divergence positive, curl zero. (c) Arrows round the centre counterclockwise, long near the "
       "centre and short far out; divergence zero, curl zero. (d) Arrows round the centre counterclockwise, short "
       "near the centre and long far out, and the wheel turns counterclockwise; divergence zero, curl positive. "
       "(e) Arrows to the right in the upper half and to the left in the lower half, longer farther from the middle, "
       "and the wheel turns clockwise; divergence zero, curl negative.")

G = np.arange(-1.05, 1.06, 0.42)


@figure("f3-06-five-fields", size=(FULL, 1.75), panels=5, alt=ALT)
def five(*cs):
    for k, (c, f, (d, cu)) in enumerate(zip(cs, FIELDS, SIGNS)):
        c.view(-1.3, 1.3, -1.95, 1.3)
        c.rounded_rect(-1.3, -1.3, 1.3, 1.3, 0.08, color="muted", width=0.4)
        skip = lambda x, y: math.hypot(x - 0.7, y + 0.42) < 0.28 or math.hypot(x + 0.63, y + 0.42) < 0.25
        arrow_grid(c, f, G, G, scale=0.28 if k != 2 else 0.22, cap=0.34, skip=skip, least=0.05)
        if k in (2, 3):
            c.point((0.0, 0.0), r=1.2)
        box(c, (-0.63, -0.42), 0.34, color="accent")
        paddle(c, (0.7, -0.42), 0.17, angle=20.0)
        if cu != "0":
            turn(c, (0.7, -0.42), 0.3, 1 if cu == "+" else -1, a0=60, span=120)
        c.text((-1.3, -1.62), "div", pos="right", size="small")
        c.label((-0.35, -1.62), d, pos="center")
        c.text((0.05, -1.62), "curl", pos="right", size="small")
        c.label((1.1, -1.62), cu, pos="center")
