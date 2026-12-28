"""E3, Chapter 11, fig:fop-lab-setup. The set-up of the lab, not to scale, with no numbers except L and f.

(a) Seen from above. A laser pointer at the left sends its beam (accent) to a card with a slit between two razor
    blades; behind the slit the light spreads in a light fan to a wall at the right (a line with hatching behind
    it). A sheet of paper hangs on the wall, and a ruler is taped below the pattern (drawn as a thin strip in front
    of the paper, since from above it lies under the pattern); these and the wall are named at its right. A phone on
    a stack of books stands beside the beam, below it in the drawing, and looks at the paper (two dotted lines of
    sight). A dimension L runs from the slit to the wall above the drawing.
(b) The mesh, from the side. The beam comes from the left; the gauze of a tea strainer (a dotted line) lies flat
    against one lens of a pair of reading glasses (a biconvex outline); the lens brings the beam together on a
    sheet of paper (a line, edge on) a distance f behind it. Beside it the paper is drawn face on, joined to it by
    two dotted lines, with a small square grid of dots, the middle one the largest. A dimension f runs under it.
"""

import numpy as np

from _e3_11b import W, lens_outline
from phb.figlib import figure, style
from phb.figlib import physics as ph

XS, XW = 1.6, 5.1                  # the slit and the wall in (a)
XL, XP = 1.6, 3.6                  # the lens and the paper in (b)

ALT = ("Two sketches, not to scale. (a) Seen from above: a laser pointer at the left sends its beam to a card with "
       "a slit between two razor blades; behind the slit the light spreads in a fan to a sheet of paper on a wall at "
       "the right, a distance L away, with a ruler taped below the pattern. A phone on a stack of books stands "
       "beside the beam and looks at the paper. (b) From the side: the beam comes from the left through the gauze "
       "of a tea strainer, which lies flat against one lens of a pair of reading glasses; the lens brings the beam "
       "together on a sheet of paper a distance f behind it. The paper, drawn again face on, shows a small square "
       "grid of dots.")


def rect(c, x0, y0, x1, y1, fill="white", color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


@figure("e3-11-lab-setup", size=(W(1.0), 1.9), panels=2, share=True, ratios=(1.27, 1), alt=ALT)
def setup(a, b):
    # ------------------------------------------------------------------------------------ (a) from above
    a.rounded_rect(0.0, -0.1, 0.8, 0.1, 0.04, color="ink", width=style.CTRL, fill="light")
    a.text((0.4, -0.1), "laser pointer", pos="below", gap=2)
    a.path([(0.8, 0), (XS, 0)], color="accent", width=style.CURVE)
    a.region([(XS + 0.06, 0.0), (XW - 0.12, 0.55), (XW - 0.12, -0.55)], color="accent", k=0.85)
    a.path([(XS + 0.06, 0), (XW - 0.12, 0)], color="accent", width=style.CURVE)
    rect(a, XS, -0.55, XS + 0.06, 0.55)
    rect(a, XS - 0.08, 0.035, XS, 0.42, fill="light")
    rect(a, XS - 0.08, -0.42, XS, -0.035, fill="light")
    a.text((XS + 0.03, -0.55), "slit", pos="below", gap=2)
    # the wall, the paper and the ruler
    a.segment((XW, -1.1), (XW, 1.1), color="ink", width=style.CTRL)
    for y in np.linspace(-1.0, 1.0, 11):
        a.segment((XW, y), (XW + 0.1, y + 0.08), color="ink", width=style.CONSTR)
    a.text((XW + 0.12, -1.0), "wall", pos="right", gap=1.5)
    rect(a, XW - 0.06, -0.7, XW, 0.7)
    rect(a, XW - 0.12, -0.55, XW - 0.06, 0.55, fill="light")
    for y, x0, name in ((0.4, XW - 0.03, "paper"), (-0.4, XW - 0.09, "ruler")):
        a.segment((x0, y), (XW + 0.3, y), color="ink", width=style.CONSTR)
        a.text((XW + 0.3, y), name, pos="right", gap=1.5)
    # the phone on its books
    rect(a, 3.1, -1.35, 3.8, -0.85, fill="light")
    rect(a, 3.3, -1.12, 3.62, -0.98, fill="#1F2937")
    for y in (0.6, -0.6):
        a.segment((3.62, -1.05), (XW - 0.12, y), color="ink", width=style.CONSTR, dash="dotted")
    a.text((3.45, -1.35), "phone on books", pos="below", gap=2)
    ph.dimension(a, (XS + 0.03, 0.6), (XW, 0.6), None, offset=0.6, color="ink")
    a.label(((XS + XW) / 2, 1.2), "L", pos="above", gap=1.5)
    a.caption = "seen from above"
    # ------------------------------------------------------------------------------------ (b) the mesh
    for y in (0.25, -0.25):
        b.path([(0.0, y), (XL - 0.2, y)], color="accent", width=style.CURVE)
        b.arrow((0.0, y), (0.7, y), color="accent", width=style.CURVE)
        b.path([(XL, y), (XP, 0.0)], color="accent", width=style.CURVE)
    b.text((0.45, -0.25), "beam", pos="below", gap=2)
    b.segment((XL - 0.2, -0.6), (XL - 0.2, 0.6), color="ink", width=style.CURVE, dash="dotted")
    b.text((XL - 0.2, 0.6), "gauze", pos="above left", gap=1)
    lens_outline(b, XL, 0.7)
    b.text((XL, -0.7), "reading glasses", pos="below", gap=2)
    b.segment((XP, -0.8), (XP, 0.8), color="ink", width=style.CTRL)
    b.text((XP, -0.8), "paper", pos="below", gap=2)
    # the paper face on, with its dots
    x0, x1, h = 4.1, 5.1, 0.5
    rect(b, x0, -h, x1, h)
    for y in (0.2, -0.2):
        b.segment((XP, y), (x0, 2.5 * y), color="ink", width=style.CONSTR, dash="dotted")
    for i in range(-2, 3):
        for j in range(-2, 3):
            b.point(((x0 + x1) / 2 + 0.18 * i, 0.18 * j), r=2.2 if i == j == 0 else 1.2)
    b.text(((x0 + x1) / 2, h), "on the paper", pos="above", gap=2)
    ph.dimension(b, (XL, -1.45), (XP, -1.45), None, color="ink")
    b.label(((XL + XP) / 2, -1.45), "f", pos="below", gap=1.5)
    b.caption = "the mesh"
