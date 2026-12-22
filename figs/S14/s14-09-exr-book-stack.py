"""S14, Chapter 9, fig:wgt-exr-book-stack (exr:wgt-book-stack, made up). Three books in a stack on a table: A at the
bottom (1.20 kg), B in the middle (0.80 kg), C on top (0.50 kg) (STACK_M of _s14_09c). (a) The stack and nothing else.
(b) The same stack with a hand that presses down on C with 4.0 N (STACK_PUSH), drawn as a push arrow onto the top of C.
No other forces: the problem asks for the diagrams. One canvas in inches.
"""

from _s14_09c import STACK_M, STACK_PUSH, book, table

from phb.figlib import figure
from phb.figlib import physics as ph

W = (0.86, 0.76, 0.66)        # the widths of A, B and C
H = (0.15, 0.12, 0.10)        # their thicknesses
TOP = 0.6                     # the top of the table
L = 0.42                      # the length of the push arrow

assert STACK_M == (1.2, 0.80, 0.50) and STACK_PUSH == 4.0

ALT = ("Two drawings of a table with three closed books in a stack on it. The bottom book is marked A and 1.20 kg, "
       "the middle book B and 0.80 kg, and the top book C and 0.50 kg. (a) Nothing else touches the books. (b) An "
       "arrow points down onto the top of book C, marked push of the hand, 4.0 N.")

NAMES = ("A", "B", "C")
MASS = ("1.20 kg", "0.80 kg", "0.50 kg")


def stack(c, x):
    """The table with its middle at x and the three books on it. Gives back the middle of the top of C and the
    right ends of the books, with their middle heights."""
    ph.ground(c, x - 0.8, x + 0.8, 0.0)
    table(c, x - 0.68, x + 0.68, TOP, legs=TOP)
    y, ends = TOP, []
    for w, h, n in zip(W, H, NAMES):
        top = book(c, x - w / 2, y, w, h, name=n)
        ends.append((x + w / 2, y + h / 2))
        y += h
    return top, ends


@figure("s14-09-exr-book-stack", size=(4.3, 1.55), alt=ALT)
def book_stack(c):
    c.text((-0.85, 1.35), "(a)", pos="right")
    _, ends = stack(c, 0.0)
    for (xe, ye), m in zip(ends, MASS):
        c.text((xe, ye), m, pos="right", gap=4)

    x = 2.45
    c.text((x - 0.85, 1.35), "(b)", pos="right")
    top, _ = stack(c, x)
    ph.force(c, (top[0], top[1] + L), (0.0, -L), kind="push")
    c.text((top[0], top[1] + L / 2), "push of the hand, 4.0 N", pos="right", gap=4)
