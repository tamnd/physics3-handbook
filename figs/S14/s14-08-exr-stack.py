"""S14, Chapter 8, fig:trd-exr-stack (exr:trd-stack, made up: the book 6.0 N, the box 40 N; STACK_* of _s14_08c).
(a) The scene: a book lies on a box, and the box stands on the floor. (b) The same three bodies drawn apart, one above
the other, each inside its own dashed line: the book, the box and a piece of the floor. No arrows: the reader draws
the forces. One canvas in inches.
"""

from _s14_08c import STACK_BOOK, STACK_BOX

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW, BH = 0.62, 0.1           # the book
XW, XH = 0.9, 0.6            # the box
assert (STACK_BOOK, STACK_BOX) == (6.0, 40.0)

ALT = ("Two drawings. (a) A thin book lies on a large box, and the box stands on the floor. The book is marked "
       "book, 6.0 N, and the box is marked box, 40 N. (b) The book, the box and a piece of the floor drawn apart, "
       "one above the other. A dashed line goes around each of them, and each has its name beside it.")


def book(c, x, y):
    """The book with its lower left corner at (x, y)."""
    c.rounded_rect(x, y, x + BW, y + BH, 0.015, color="ink", width=style.VECTOR, fill="muted!55")


def box(c, x, y):
    """The box with its lower left corner at (x, y)."""
    ph.block(c, (x + XW / 2, y + XH / 2), w=XW, h=XH, fill="muted")


@figure("s14-08-exr-stack", size=(3.9, 2.25), alt=ALT)
def stack(c):
    c.text((-0.05, 2.1), "(a)", pos="right")
    ph.ground(c, 0.0, 1.6, 0.0)
    box(c, 0.35, 0.0)
    book(c, 0.49, XH)
    c.text((0.8, XH / 2), "box, 40 N", pos="center")
    c.text((0.8, XH + BH), "book, 6.0 N", pos="above", gap=4)

    x0 = 2.25
    c.text((x0 - 0.3, 2.1), "(b)", pos="right")
    yb = 1.72
    book(c, x0 + 0.14, yb)
    c.rounded_rect(x0 + 0.06, yb - 0.08, x0 + 0.14 + BW + 0.08, yb + BH + 0.08, 0.06, color="ink",
                   width=style.CTRL, dash="dashed")
    c.text((x0 + 0.14 + BW + 0.08, yb + BH / 2), "book", pos="right", gap=4)
    yx = 0.78
    box(c, x0, yx)
    c.rounded_rect(x0 - 0.08, yx - 0.08, x0 + XW + 0.08, yx + XH + 0.08, 0.06, color="ink", width=style.CTRL,
                   dash="dashed")
    c.text((x0 + XW + 0.08, yx + XH / 2), "box", pos="right", gap=4)
    yf = 0.3
    ph.ground(c, x0 - 0.05, x0 + XW + 0.05, yf)
    c.rounded_rect(x0 - 0.12, yf - 0.24, x0 + XW + 0.12, yf + 0.1, 0.06, color="ink", width=style.CTRL,
                   dash="dashed")
    c.text((x0 + XW + 0.12, yf - 0.07), "floor", pos="right", gap=4)
