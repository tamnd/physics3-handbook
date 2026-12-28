"""S15, Chapter 8, fig:cmo-shape (sec:cmo-plumb-lab, the still of the moving figure cmo-shape). The card L of
ex:cmo-l-shape with a square 4 cm on a side cut off the end of its foot (_s15_08c.CUT, outline(CUT)), on x and y
axes from the outer corner O. The cut square is dashed. The old centre of mass (6.44, 6.44) cm is a hollow dot, and
the new one (_s15_08c.G_CUT, (5.0, 7.0) cm) is the sign of a centre of mass. Two dashed plumb lines, from hole 1 at
(2, 19) cm and hole 4 at (15, 2) cm, cross at the new centre, in the gap between the arms.
"""

import math

from _s15_08c import CUT, G0, G_CUT, HOLES_CUT, L_L, L_W, outline

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("An L shape of card on x and y axes from O, its outer corner. A square at the end of the foot has been cut "
       "off, and its place is a dashed square marked 4 cm. Two holes are marked 1, at the top of the upright, and "
       "4, near the new end of the foot. A dashed line runs from each hole into the gap between the arms, and the "
       "two lines cross at the sign of a centre of mass, a circle in four quarters. A small hollow dot sits a "
       "little lower and to the right of it, also in the gap.")


def ray(h, g, past=3.0):
    dx, dy = g[0] - h[0], g[1] - h[1]
    n = math.hypot(dx, dy)
    return h, (g[0] + past * dx / n, g[1] + past * dy / n)


@figure("s15-08-shape", size=(3.4, 2.6), alt=ALT)
def shape(a):
    a.polygon(outline(CUT), fill="light", color="ink", width=style.VECTOR)
    x0 = L_L - CUT
    a.polygon([(x0, 0), (L_L, 0), (L_L, CUT), (x0, CUT)], color="muted", width=style.CTRL, dash="dashed")
    ph.dimension(a, (L_L, 0), (x0, 0), r"4\,\mathrm{cm}", offset=1.2)
    a.path([(0, 0), (23.5, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, 0), (0, 23.0)], color="ink", width=style.AXIS, arrow="->")
    a.label((23.5, 0), "x", pos="right")
    a.label((0, 23.0), "y", pos="above")
    a.label((0, 0), "O", pos="below left", math=False, gap=3)
    for k, pos in ((1, "right"), (4, "above")):
        h = HOLES_CUT[k]
        p, q = ray(h, G_CUT)
        a.segment(p, q, color="accent", width=style.CTRL, dash="dashed")
        a.point(h, hollow=True, r=1.6)
        a.text(h, str(k), pos=pos, gap=3)
    a.point(G0, hollow=True, r=1.8)
    ph.cm_mark(a, G_CUT, r=0.6)
    assert L_W == CUT
