"""M2, Chapter 4, fig:cpl-three-springs. (a) mod:cpl-two-masses: two blocks of mass m between two walls, joined by
the outer springs k and the coupling spring k_c, with the displacements x1 and x2 from the dotted places of
equilibrium, here x2 > x1 > 0. (b) The horizontal forces on each block in that case (the force arrows not to
scale): kx1 to the left and k_c(x2 - x1) to the right on block 1; kx2 and k_c(x2 - x1) to the left on block 2."""

from _m2_04 import blocks
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Part a: two blocks of mass m on a floor between two walls. A spring k joins each block to its wall, and a "
       "spring k c joins the blocks. Dotted lines mark the places of the blocks at equilibrium. Block 1 is moved a "
       "little to the right, by x 1, and block 2 more to the right, by x 2. Part b: the two blocks drawn apart. "
       "Block 1 has an arrow k x 1 to the left and an arrow k c times x 2 minus x 1 to the right. Block 2 has two "
       "arrows to the left, k x 2 and k c times x 2 minus x 1.")


@figure("m2-04-three-springs", size=(FULL, 2.7), alt=ALT)
def three_springs(c):
    c.view(0, 10.6, 0, 5.4)
    y = 2.9
    d1, d2 = 0.3, 0.65
    e1, e2 = blocks(c, 0.6, 10.0, y, d1, d2, w=0.8, h=0.6)
    top = y + 0.6 + 0.3
    for e, d, lab in ((e1, d1, "x_1"), (e2, d2, "x_2")):
        c.arrow((e, top), (e + d, top), color="ink", width=0.8)
        c.label((e + d / 2, top), lab, pos="above")
    c.text((0.15, 5.15), "(a)", pos="right")
    c.text((0.15, 2.05), "(b)", pos="right")
    yb = 1.0
    b1 = ph.block(c, (2.6, yb), 0.8, 0.6, label="m")
    b2 = ph.block(c, (8.3, yb), 0.8, 0.6, label="m")
    ph.force(c, (2.6 - 0.4, yb), (-1.0, 0), r"kx_1", pos="above")
    ph.force(c, (2.6 + 0.4, yb), (1.3, 0), r"k_\mathrm{c}(x_2 - x_1)", pos="above")
    ph.force(c, (8.3 - 0.4, yb + 0.15), (-1.6, 0), r"kx_2", pos="above")
    ph.force(c, (8.3 - 0.4, yb - 0.15), (-1.3, 0), r"k_\mathrm{c}(x_2 - x_1)", pos="below")
    del b1, b2
