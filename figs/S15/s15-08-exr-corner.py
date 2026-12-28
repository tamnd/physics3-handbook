"""S15, Chapter 8, fig:cmo-exr-corner (exr:cmo-cut-corner). A uniform card 30 cm wide and 20 cm tall, with the origin
O at its lower left corner, the x axis along the bottom edge and the y axis up the left edge. A square of side s is
cut from the upper right corner: it is drawn dashed and empty, at the side s = 10 cm of part (b) (CC_* of
_s15_08d.py). The centre of mass is left for the reader, so it is not drawn.
"""

from _s15_08d import CC_A, CC_B, CC_S

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (CC_A, CC_B, CC_S) == (30.0, 20.0, 10.0)

ALT = ("A rectangle of card on x and y axes from O, its lower left corner. The bottom edge is marked 30 cm and "
       "the left edge 20 cm. A square at the upper right corner is cut away: its outline is dashed and it is "
       "empty. Its two sides are marked s.")

S = CC_S


@figure("s15-08-exr-corner", size=(3.0, 2.25), alt=ALT)
def corner(c):
    out = [(0, 0), (CC_A, 0), (CC_A, CC_B - S), (CC_A - S, CC_B - S), (CC_A - S, CC_B), (0, CC_B)]
    c.polygon(out, fill="light", color="ink", width=style.VECTOR)
    c.path([(CC_A - S, CC_B), (CC_A, CC_B), (CC_A, CC_B - S)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0, 0), (35.0, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, 25.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((35.0, 0), "x", pos="right")
    c.label((0, 25.0), "y", pos="above")
    c.label((0, 0), "O", pos="below left", math=False, gap=3)
    ph.dimension(c, (0, 0), (CC_A, 0), r"30\,\mathrm{cm}", offset=-3.2)
    ph.dimension(c, (0, CC_B), (0, 0), r"20\,\mathrm{cm}", offset=-3.2)
    c.label((CC_A - S / 2, CC_B), "s", pos="above", gap=3)
    c.label((CC_A, CC_B - S / 2), "s", pos="right", gap=3)
    c.view(-8.5, 37.5, -6.5, 26.5)
