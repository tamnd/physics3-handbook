"""F3, Chapter 9, fig:crv-exr-turntable. The roundabout of exr:crv-turntable-walk, seen from above.

A disc of radius 3.0 m with its centre marked, turning counterclockwise at omega (the arrow on the arc outside the rim,
from 100 to 150 degrees). The painted line runs from the centre to the rim at 30 degrees, dashed, and the child is a
dot on it at r = 2.0 m, with the arrow of r-dot along the line (0.6 m long) and the distance r marked by a brace.
"""

from _f3_09 import polar, rhat

from phb.figlib import HALF, figure, style, tint

RD, RC, P = 3.0, 2.0, 30.0

ALT = ("A round platform seen from above, with a curved arrow outside its rim showing that it turns "
       "counterclockwise at the rate omega. A dashed line runs straight from the centre to the rim. A dot on the "
       "line, two thirds of the way out, is the child, at the distance r from the centre, and an arrow r dot "
       "along the line shows her walking outward.")


@figure("f3-09-exr-turntable", size=(HALF, 2.3), alt=ALT)
def exr_turntable(c):
    c.view(-3.6, 3.6, -3.4, 3.6)
    c.circle((0, 0), RD, color="ink", width=style.VECTOR, fill=tint("ink", 0.94))
    c.point((0, 0), r=1.6)
    c.segment((0, 0), polar(RD, P), color="ink", width=style.CTRL, dash="dashed")
    c.arc((0, 0), RD + 0.3, 100.0, 150.0, color="accent", width=style.CURVE, arrow="->")
    c.label(polar(RD + 0.3, 125.0), "\\omega", pos="above left", color="accent", gap=2)
    q = polar(RC, P)
    c.brace((0, 0), q, label="r")
    c.arrow(q, q + 0.6 * rhat(P), color="accent", width=style.CURVE)
    c.label(q + 0.6 * rhat(P), "\\dot r", pos="below right", color="accent", gap=2)
    c.point(q, r=2.6)
