"""F3, Chapter 3, fig:itg-exr-rod-gravity. A small body and a thin rod on one line (exr:itg-rod-gravity).

Drawn with L = d. The body m sits at the origin; the rod runs from d to d + L along the x axis, with an element dx at
x shaded darker. Dimension lines mark d and L, and x is measured from the origin.
"""

from _f3_03 import BODY

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

D, L = 1.2, 1.2
T = 0.07                                      # the half thickness of the rod
X, DX = 1.85, 0.16                            # the element drawn

ALT = ("A horizontal x axis. A dot labelled m sits at the origin. A thin grey rod lies on the axis from d to d plus "
       "L, with L equal to d in the drawing. A short darker piece of the rod, of length dx, sits at the distance x "
       "from the origin. Dimension lines below the axis mark d, from the origin to the near end of the rod, and L, "
       "the length of the rod; one above marks x, from the origin to the element.")


@figure("f3-03-exr-rod-gravity", size=(3.6, 1.4), alt=ALT)
def rod(c):
    c.arrow((-0.25, 0), (D + L + 0.45, 0), width=style.AXIS)
    c.label((D + L + 0.45, 0), "x", pos="right", gap=3)
    c.polygon([(D, -T), (D + L, -T), (D + L, T), (D, T)], fill=BODY, width=style.VECTOR)
    c.polygon([(X, -T), (X + DX, -T), (X + DX, T), (X, T)], fill=tint("ink", 0.55), width=style.VECTOR)
    c.point((0, 0), r=2.4)
    c.label((0, 0), "m", pos="above", gap=4)
    c.label((X + DX / 2, T), "\\mathrm{d}x", pos="above", gap=3)
    ph.dimension(c, (0, -0.35), (D, -0.35), "d")
    ph.dimension(c, (D, -0.35), (D + L, -0.35), "L")
    ph.dimension(c, (0, 0.5), (X, 0.5), "x")
    c.view(-0.35, D + L + 0.7, -0.62, 0.75)
