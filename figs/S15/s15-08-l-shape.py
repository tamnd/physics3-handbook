"""S15, Chapter 8, fig:cmo-l-shape (ex:cmo-l-shape). (a) A uniform card L, arms 20 cm long and 4 cm wide, cut along
a dashed line into rectangle A (the upright) and rectangle B (the rest of the foot), the origin O at the outer corner.
The centres of A and B are dots, joined by a thin dashed line, and the centre of mass of the L (_s15_08a.L_X, L_Y)
lies on that line, outside the card. (b) The same card hangs from a pin at the top of the upright: it turns until
its centre of mass is straight under the pin, so the plumb line from the pin passes through it.
"""

import math

from _s15_08a import L_L, L_W, L_X, L_XA, L_XB, L_Y, L_YA, L_YB

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

OUT = [(0, 0), (L_L, 0), (L_L, L_W), (L_W, L_W), (L_W, L_L), (0, L_L)]

ALT = ("Two panels. (a) An L shape of card on x and y axes from O, the outer corner. A dashed line cuts it into "
       "an upright, marked A, and the rest of the foot, marked B. Each part has a dot at its centre, and a thin "
       "dashed line joins the dots. The sign of a centre of mass, a circle in four quarters, sits on this line "
       "in the gap between the arms, outside the card. The upright is marked 20 cm long, and the end of the foot "
       "4 cm wide. (b) The same card hangs from a pin at the top of its upright, turned so that its foot is low "
       "on the right. A thread with a small weight hangs straight down from the pin, past the card, and passes "
       "through the sign of the centre of mass.")


@figure("s15-08-l-shape", size=(4.7, 2.6), panels=2, ratios=(1.0, 1.0), alt=ALT)
def l_shape(a, b):
    a.caption = "two rectangles"
    b.caption = "plumb line"
    # (a)
    a.polygon(OUT, fill="light", color="ink", width=style.VECTOR)
    a.segment((L_W, 0), (L_W, L_W), dash="dashed", color="muted", width=style.CONSTR)
    a.path([(0, 0), (24.5, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, 0), (0, 24.5)], color="ink", width=style.AXIS, arrow="->")
    a.label((24.5, 0), "x", pos="right")
    a.label((0, 24.5), "y", pos="above")
    a.label((0, 0), "O", pos="below left", math=False, gap=3)
    a.segment((L_XA, L_YA), (L_XB, L_YB), dash="dashed", color="muted", width=style.CONSTR)
    a.point((L_XA, L_YA))
    a.point((L_XB, L_YB))
    a.text((L_XA, L_YA + 0.6), "A", pos="above", gap=2)
    a.text((L_XB + 0.6, L_YB), "B", pos="right", gap=2)
    ph.cm_mark(a, (L_X, L_Y), r=0.75)
    ph.dimension(a, (0, L_L), (0, 0), r"20\,\mathrm{cm}", offset=-3.0)
    ph.dimension(a, (L_L, 0), (L_L, L_W), r"4\,\mathrm{cm}", offset=-1.2)
    # (b): turn the card about the pin until the centre of mass is under it
    pin = np.array([0.0, L_L])
    v = np.array([L_X, L_Y]) - pin
    t = -math.pi / 2 - math.atan2(v[1], v[0])
    R = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])

    def turn(p):
        return tuple(R @ (np.asarray(p, float) - pin))

    b.polygon([turn(p) for p in OUT], fill="light", color="ink", width=style.VECTOR)
    g = turn((L_X, L_Y))
    bob = (0.0, min(turn(p)[1] for p in OUT) - 2.0)
    b.path([(0.0, 0.0), bob], color="ink", width=style.CTRL)
    b.circle(bob, 0.55, color="ink", width=style.VECTOR, fill="ink")
    ph.cm_mark(b, g, r=0.75)
    b.path([(-3.0, 2.5), (3.0, 2.5)], color="ink", width=style.VECTOR)
    b.path([(0.0, 2.5), (0.0, 0.0)], color="ink", width=style.VECTOR)
    b.circle((0.0, 0.0), 0.45, color="ink", width=style.VECTOR, fill="white")
    b.text((0.6, 0.6), "pin", pos="right")
