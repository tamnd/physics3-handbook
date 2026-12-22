"""F1, Chapter 7, fig:scl-exr-centrifuge. A centrifuge seen from above: the axis, the arm, a counterweight, and a
basket at radius r that holds a model of a dam, for exr:scl-centrifuge.
"""

import math

from phb.figlib import FULL, figure, tint

CX, CY = 1.45, 1.25                        # the axis on the page
R = 2.55                                   # the radius r to the middle of the basket on the page
BW, BH = 0.8, 0.7                          # the basket
RW = 0.36                                  # the radius of the rotation arrow

ALT = ("A centrifuge seen from above. An arm turns about an axis, with a rotation arrow marked omega. On the right, a "
       "basket at the radius r holds a model of a dam, drawn as a trapezoid and marked model. A short arm on the left "
       "holds a counterweight.")


@figure("f1-07-exr-centrifuge", size=(FULL, 2.4), alt=ALT)
def centrifuge(c):
    xb = CX + R
    c.path([(CX, CY), (xb - BW / 2, CY)], color="ink", width=2.4)
    c.path([(CX, CY), (CX - 0.9, CY)], color="ink", width=2.4)
    c.path([(CX - 1.2, CY - 0.18), (CX - 0.9, CY - 0.18), (CX - 0.9, CY + 0.18), (CX - 1.2, CY + 0.18)],
           color="ink", width=0.7, closed=True, fill=tint("ink", 0.7))
    c.circle((CX, CY), 0.08, color="ink", width=0.8, fill="white")
    c.path([(xb - BW / 2, CY - BH / 2), (xb + BW / 2, CY - BH / 2), (xb + BW / 2, CY + BH / 2),
            (xb - BW / 2, CY + BH / 2)], color="ink", width=0.9, closed=True, fill=tint("ink", 0.93))
    c.path([(xb - 0.3, CY - 0.13), (xb + 0.3, CY - 0.13), (xb + 0.1, CY + 0.13), (xb - 0.1, CY + 0.13)],
           color="accent", width=0.8, closed=True, fill=tint("accent", 0.6))
    c.text((xb, CY + BH / 2), "model", pos="above", gap=4)
    arc = [(CX + RW * math.cos(math.radians(a)), CY + RW * math.sin(math.radians(a))) for a in range(25, 156, 5)]
    c.path(arc, color="ink", width=0.9, arrow="->")
    c.label((CX, CY + RW), r"\omega", pos="above", gap=3)
    yr = CY - BH / 2 - 0.15
    c.path([(CX, CY - 0.12), (CX, yr - 0.06)], color="ink", width=0.4)
    c.path([(xb, CY - BH / 2), (xb, yr - 0.06)], color="ink", width=0.4)
    c.arrow((CX, yr), (xb, yr), both=True, width=0.7)
    c.label(((CX + xb) / 2, yr), "r", pos="below", gap=3)
