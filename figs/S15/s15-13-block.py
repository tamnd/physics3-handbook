"""S15, Chapter 13, fig:flu-block (the buoyant force from the pressure). A block held under water, seen from the side.
Its top face, of area A, is at the depth h_1 below the surface, and its bottom face at the depth h_2. The water
pushes down on the top with p_1 A and up on the bottom with the larger p_2 A. Pairs of equal arrows at three
heights push in on the two sides; they grow with the depth and cancel in pairs. The arrows on the top and the
bottom are drawn in proportion to the depths h_1 and h_2 (the part of the pressure from the water; the air adds the
same to both and is left out); the side arrows are in the drawing only.
"""

from _s15_13a import tank, water

from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = -0.3, 1.7            # the tank
FLOOR, SURF = -0.3, 1.5
CX, W = 0.95, 0.62            # the block
TOPF, BOTF = 1.0, 0.42        # its top and bottom faces
H1, H2 = SURF - TOPF, SURF - BOTF
KF = 0.5                      # the length of an arrow for each unit of depth
XD1, XD2 = 0.25, 0.02         # the dimension lines of h_1 and h_2

ALT = ("A block held under water in a tank, seen from the side, with the words area A in its middle. "
       "Dimension lines on the left mark the depth h_1 from the surface to its top face and the depth h_2 from the "
       "surface to its bottom face. A short arrow points down onto the top face, labelled p_1 A. A longer arrow "
       "points up onto the bottom face, labelled p_2 A. On each side, three arrows push in on the block, equal in "
       "pairs from the left and the right, longer lower down.")


@figure("s15-13-block", size=(2.9, 2.2), alt=ALT)
def picture(c):
    water(c, X0, X1, FLOOR, SURF)
    tank(c, X0, X1, FLOOR, SURF + 0.2)
    xl, xr = CX - W / 2, CX + W / 2
    ph.block(c, (CX, (TOPF + BOTF) / 2), W, TOPF - BOTF, fill="muted", k=0.6)
    c.text((CX, (TOPF + BOTF) / 2), "area $A$", pos="center")
    ph.force(c, (CX, TOPF + KF * H1), (0.0, -KF * H1), r"p_1 A", color="ink", at=0.45, pos="right")
    ph.force(c, (CX, BOTF - KF * H2), (0.0, KF * H2), r"p_2 A", color="ink", at=0.45, pos="right")
    for y in (TOPF - 0.1, (TOPF + BOTF) / 2, BOTF + 0.1):
        L = 0.3 * KF * (SURF - y)
        c.arrow((xl - L, y), (xl, y), color="ink", width=style.VECTOR)
        c.arrow((xr + L, y), (xr, y), color="ink", width=style.VECTOR)
    ph.dimension(c, (XD1, TOPF), (XD1, SURF), r"h_1", offset=0.0)
    ph.dimension(c, (XD2, BOTF), (XD2, SURF), r"h_2", offset=0.0)
    c.helper((XD1 - 0.04, TOPF), (xl - 0.02, TOPF))
    c.helper((XD2 - 0.04, BOTF), (xl - 0.02, BOTF))
