"""E3, Chapter 6, fig:frs-loop. The thin loop of the boundary conditions (sec:frs-boundary): a rectangle across the
horizontal boundary, material 1 above and material 2 below. Its long sides, of length l = 3.2 units, run along the
surface, one in each material; its short sides, of height h = 0.44 units, cross it (h is much smaller than l, asserted).
The arrows go round the loop the way of the line integral of the text, E_par1 l - E_par2 l: along +x on the side in
material 1 and back along -x on the side in material 2. The arrows E_par1 and E_par2 lie along the long sides, above
and below the loop. A stylized drawing.
"""

import numpy as np

from _e3_06 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

ELL, H = 3.2, 0.44
assert H < 0.2 * ELL
X0, X1, Y0, Y1 = -ELL / 2, ELL / 2, -H / 2, H / 2
CORNERS = [(X0, Y1), (X1, Y1), (X1, Y0), (X0, Y0)]          # the way round: along +x on top, back along -x below
assert CORNERS[1][0] - CORNERS[0][0] > 0 and CORNERS[3][0] - CORNERS[2][0] < 0

ALT = ("A horizontal boundary between material 1 above and material 2 below. A thin rectangle straddles the boundary: "
       "its long sides, of length l, run along the surface, one in each material, and its short sides, of height h, "
       "cross it. Arrows on the rectangle show the way round the loop: to the right along the side in material 1 and "
       "to the left along the side in material 2. Above the loop an arrow E parallel 1 points along the surface, and "
       "below it an arrow E parallel 2.")


@figure("e3-06-loop", size=(W(0.7), 1.75), alt=ALT)
def loop(c):
    c.region([(-2.7, 0.0), (2.7, 0.0), (2.7, -1.15), (-2.7, -1.15)], color="muted", k=0.86)
    c.segment((-2.7, 0.0), (2.7, 0.0), color="ink", width=style.VECTOR)
    pts = [np.array(p, float) for p in CORNERS]
    for i in range(4):
        p, q = pts[i], pts[(i + 1) % 4]
        m = p + (0.56 if i % 2 == 0 else 0.8) * (q - p)  # the short sides: off the boundary
        c.arrow(p, m, color="ink", width=style.CURVE)
        c.segment(m, q, color="ink", width=style.CURVE)
    c.arrow((-0.85, Y1 + 0.32), (0.85, Y1 + 0.32), color="accent", width=style.CURVE)
    c.label((0.0, Y1 + 0.32), r"E_{\parallel 1}", pos="above", color="accent", gap=2.5)
    c.arrow((-0.85, Y0 - 0.32), (0.85, Y0 - 0.32), color="accent", width=style.CURVE)
    c.label((0.0, Y0 - 0.32), r"E_{\parallel 2}", pos="below", color="accent", gap=2.5)
    ph.dimension(c, (X0, Y1), (X1, Y1), r"\ell", offset=0.95)
    ph.dimension(c, (X1, Y0), (X1, Y1), None, offset=-0.5)
    c.label((X1 + 0.5, Y1 + 0.04), "h", pos="above", gap=2.5)  # off the boundary line
    c.text((-2.7, 1.25), "material 1", pos="below right")
    c.text((-2.7, -1.15), "material 2", pos="above right")
