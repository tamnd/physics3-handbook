"""F4, Chapter 5, fig:lpl-block. A system as a box, in time and in the s plane.

Top row: the input x(t) goes into the box h(t), and the output is the convolution y = h * x. Bottom row: X(s) goes
into the box H(s), and the output is the product Y = H X. Vertical arrows between the rows mark the transform. No
numbers are computed.
"""

from phb.figlib import FULL, figure, style

ALT = ("A diagram of two rows. In the top row an arrow labelled x of t enters a box labelled h of t, and an arrow "
       "leaves it labelled y equals h convolved with x. In the bottom row an arrow labelled X of s enters a box "
       "labelled H of s, and an arrow leaves it labelled Y equals H times X. Arrows between the rows are marked "
       "transform.")


def row(c, y, xin, hb, yout):
    c.arrow((0.0, y), (1.3, y), label=xin, pos="above", at=0.45)
    c.rounded_rect(1.3, y - 0.3, 2.7, y + 0.3, 0.08, color="ink", width=style.VECTOR)
    c.label((2.0, y), hb, pos="center", gap=0)
    c.arrow((2.7, y), (4.0, y))
    c.label((4.05, y), yout, pos="right", gap=2)


@figure("f4-05-block", size=(FULL, 1.45), alt=ALT)
def block(c):
    c.view(-0.2, 6.4, -0.55, 1.95)
    row(c, 1.5, "x(t)", "h(t)", "y(t) = (h * x)(t)")
    row(c, 0.0, "X(s)", "H(s)", "Y(s) = H(s)\\,X(s)")
    for x in (0.65, 4.6):
        c.arrow((x, 1.2), (x, 0.3), color="accent", both=True)
    c.text((0.75, 0.75), "transform", pos="right", size="small", color="accent")
