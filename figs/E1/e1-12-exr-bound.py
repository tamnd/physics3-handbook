"""E1, Chapter 12, fig:mxw-exr-bound. A slab from x = 0 to x = L whose polarization P = P0 x/L grows to the right:
arrows of P with lengths in proportion to x at five depths and three heights, and the bound charge + on the right
face only (the left face has P = 0)."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A slab of dielectric between x equals 0 and x equals L. Arrows of the polarization P point to the right, and "
       "they grow from nothing at the left face to their longest at the right face. Plus signs mark bound charge "
       "on the right face; the left face has none.")


@figure("e1-12-exr-bound", size=(WIDE * 0.75, 1.9), alt=ALT)
def exr_bound(c):
    c.view(-0.5, 3.4, -1.25, 1.2)
    c.region([(0, -0.8), (2.5, -0.8), (2.5, 0.8), (0, 0.8)], color="muted", k=0.85, edge="ink")
    for x in (0.5, 1.0, 1.5, 2.0):
        for y in (-0.5, 0.0, 0.5):
            length = 0.25 * x
            c.arrow((x - length / 2, y), (x + length / 2, y), color="accent")
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        c.text((2.5, y), "+", pos="right", color="accent", size="footnotesize")
    c.label((1.25, 0.8), r"\mathbf{P} = P_0\,x/L\ \hat{\mathbf{x}}", pos="above", color="accent")
    ph.dimension(c, (0, -0.8), (2.5, -0.8), label="L", offset=-0.25)
    c.label((0, -0.8), "0", pos="below left", size="footnotesize")
