"""S14, Chapter 8, fig:trd-exr-toy-cart (exr:trd-toy-cart, made up). A child pulls a toy cart along a level floor at a
steady speed with a level string. (a) The scene: the floor, the cart (its string tied to the top of its front side),
and the child, who walks to the right with the string in the hand behind him. (b) The cart as a box with its four
forces from the centre: the weight and the push of the floor (equal, up and down), the rolling resistance of the
floor and the pull of the string (equal, along the floor). No values: the problem asks only which forces are equal.
One canvas in inches.
"""

from _s14_08c import kid

from phb.figlib import figure
from phb.figlib import physics as ph

V, H = 0.42, 0.36            # the lengths of the arrows up and down, and along the floor
X, Y = 3.25, 0.62            # the centre of the box in (b)
TIE = 0.43                   # the height of the string

ALT = ("Two drawings. (a) A stick child walks to the right along a floor. With the hand behind him he pulls a toy "
       "cart on a level string. (b) The cart as a box with four arrows from its centre. The arrow marked push of "
       "the floor points up, and the arrow marked weight points down, with the same length. The arrow marked pull "
       "of the string points forward, and the arrow marked rolling resistance points back, with the same length.")


@figure("s14-08-exr-toy-cart", size=(4.9, 1.45), alt=ALT)
def toy_cart(c):
    c.text((-0.05, 1.3), "(a)", pos="right")
    ph.ground(c, 0.0, 1.95, 0.0)
    ph.cart(c, (0.5, 0.0), w=0.8, h=0.32, r=0.07, color="muted")
    hand, _ = kid(c, (1.62, 0.0), h=0.8, facing=1, arm=-143.0)
    ph.rope(c, [(0.9, TIE), (float(hand[0]), TIE)])

    c.text((2.05, 1.3), "(b)", pos="right")
    ph.block(c, (X, Y), w=0.32, h=0.22, fill="muted")
    up = ph.force(c, (X, Y), (0.0, V), kind="normal")
    dn = ph.force(c, (X, Y), (0.0, -V), kind="weight")
    fw = ph.force(c, (X, Y), (H, 0.0), kind="tension")
    bk = ph.force(c, (X, Y), (-H, 0.0), kind="friction")
    c.text(up, "push of the floor", pos="right", gap=3, color="series3")
    c.text(dn, "weight", pos="right", gap=3, color="series1")
    c.text(fw, "pull of the string", pos="right", gap=3, color="series4")
    c.text(bk, "rolling resistance", pos="left", gap=3, color="series2")
