"""F3, Chapter 1, fig:vec-ring-sum. The components of ex:vec-third-rope.

F1 = (40, 0) N and F2 = (-15.0, 25.98) N start at the ring; their sum is (25.0, 25.98) N, drawn thin with dashed lines
to its components; F3 = (-25.0, -25.98) N cancels it. The scale is 0.04 units of the drawing per newton.
"""

import numpy as np
from _f3_01 import F1, F2, F3, PULLS, ring

from phb.figlib import figure, style

S = 0.04
SUM = F1 + F2
assert np.allclose(SUM, (25.0, 25.98), atol=0.005)

ALT = ("Axes x and y with the ring at the origin. The arrow F 1 goes to the right, F 2 goes up to the left, and a "
       "thin arrow F 1 + F 2 goes up to the right. Dashed lines from its tip meet the x axis at 25.0 N and the y axis "
       "at 25.98 N. The arrow F 3 goes down to the left, as long as the sum and opposite to it.")


@figure("f3-01-ring-sum", size=(4.2, 3.0), alt=ALT)
def ringsum(c):
    c.axes(-1.25, 1.85, -1.2, 1.3, xticks=(), yticks=())
    c.helper(S * SUM, (S * SUM[0], 0))
    c.helper(S * SUM, (0, S * SUM[1]))
    c.label((S * SUM[0], 0), "25.0\\ \\mathrm{N}", pos="below right")
    c.label((0, S * SUM[1]), "25.98\\ \\mathrm{N}", pos="above left")
    c.arrow((0, 0), S * SUM, label="\\mathbf{F}_1 + \\mathbf{F}_2", at=1.0, pos="above right")
    for k, (F, name, pos) in enumerate(((F1, "\\mathbf{F}_1", "below"), (F2, "\\mathbf{F}_2", "left"),
                                        (F3, "\\mathbf{F}_3", "left"))):
        c.arrow((0, 0), S * F, color=PULLS[k], width=style.CURVE, label=name, at=1.0, pos=pos)
    ring(c, r=0.07)
