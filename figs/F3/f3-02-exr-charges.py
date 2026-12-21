"""F3, Chapter 2, fig:ser-exr-charges. A charged bead on a wire between two fixed charges (@exr:ser-charges).

Two charges Q at x = -d and x = +d (d = 1.5 in the drawing) on a horizontal wire, and a bead q at x = 0.3 d. The two
repulsions on the bead are k Q q/(d + x)^2 to the right and k Q q/(d - x)^2 to the left; they are drawn above the
wire at one scale, the larger 0.75 long, and the smaller is 0.29 times it (asserted). Their sum, above them in the
accent, points to the middle. The figure shows the set-up, not the spring constant that the exercise asks for.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

D, X = 1.5, 0.45
assert abs(X / D - 0.3) < 1e-12
F_LEFT = 1 / (D + X) ** 2                         # the push of the charge at -d, to the right
F_RIGHT = 1 / (D - X) ** 2                        # the push of the charge at +d, to the left
NET = F_LEFT - F_RIGHT
assert NET < 0 and round(F_LEFT / F_RIGHT, 2) == 0.29
S = 0.75 / F_RIGHT

ALT = ("A horizontal wire with a fixed charge Q at each end, at x = minus d and x = plus d, and the origin O marked "
       "in the middle. A bead q on the wire sits at the distance x to the right of O. Above the bead, a short arrow "
       "points to the right, the push of the far charge, and a longer arrow points to the left, the push of the near "
       "charge. Above them an arrow in the accent colour, their sum, points to the left, back to the middle.")


@figure("f3-02-exr-charges", size=(3.6, 1.7), alt=ALT)
def charges(c):
    c.segment((-D - 0.3, 0), (D + 0.3, 0), color="ink", width=style.VECTOR)
    c.tick((0, 0), (0, 1), length=6)
    c.label((0, 0), "O", pos="below left", gap=3)
    for x in (-D, D):
        ph.charge(c, (x, 0), 1.0, r=0.13)
        c.label((x, 0), "Q", pos="above", gap=10)
    ph.charge(c, (X, 0), 1.0, r=0.08)
    c.label((X, 0), "q", pos="below right", gap=6)
    c.helper((X, 0.1), (X, 0.72))
    c.arrow((X, 0.28), (X + S * F_LEFT, 0.28), color="ink", width=style.VECTOR)
    c.arrow((X, 0.48), (X - S * F_RIGHT, 0.48), color="ink", width=style.VECTOR)
    c.arrow((X, 0.72), (X + S * NET, 0.72), color="accent", width=style.CURVE)
    ph.dimension(c, (0, 0), (X, 0), "x", offset=-0.5)
    ph.dimension(c, (0, 0), (D, 0), "d", offset=-0.85)
    ph.dimension(c, (-D, 0), (0, 0), "d", offset=-0.85)
