"""S14, Chapter 9, fig:wgt-bridge (sec:wgt-normal), the still version of the moving figure wgt-bridge. Clement's
bridging analogy: one book on three supports, (a) a soft spring, (b) a thin board across two bricks, (c) a table. The
dent of each support is drawn much larger than it is, and a dashed line marks the top of the support without the book.
Beside each scene a free-body diagram of the book: the normal force of the support up and the weight down, both of the
same length in all three panels (the book is at rest). No numbers.
"""

import numpy as np

from _s14_09a import board, book

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 0.3                       # the length of each arrow of the free-body diagrams, the same in all panels
FBD = np.array([0.78, 0.52])  # the middle of the box of each free-body diagram

ALT = ("Three panels, each with one book and a small free-body diagram beside it. (a) The book on a plate on top of "
       "a squeezed spring; a dashed line higher up marks the top of the spring without the book. (b) The book on a "
       "thin board across two bricks; the board bends down in the middle, below a dashed straight line. (c) The book "
       "on a table whose top bends a little, below a dashed straight line. In each free-body diagram an arrow up, "
       "marked F N, and an arrow down, marked F g, have the same length in all three panels.")


def diagram(c):
    x, y = FBD
    c.rounded_rect(x - 0.1, y - 0.04, x + 0.1, y + 0.04, 0.01, color="ink", width=style.CTRL, fill="muted!45")
    ph.force(c, (x, y + 0.04), (0.0, F), kind="normal")
    ph.force(c, (x, y - 0.04), (0.0, -F), kind="weight")
    c.label((x, y + 0.04 + F / 2), "F_N", pos="right", gap=4, color="series3")
    c.label((x, y - 0.04 - F / 2), "F_g", pos="right", gap=4, color="series1")


@figure("s14-09-bridge", size=(5.3, 1.75), panels=3, alt=ALT)
def bridge(a, b, c):
    a.caption = "a soft spring"
    ph.ground(a, -0.4, 0.4, 0.0)
    ph.spring(a, (0.0, 0.0), (0.0, 0.34), coils=6, width=0.2, lead=0.03)
    a.rounded_rect(-0.16, 0.34, 0.16, 0.37, 0.008, color="ink", width=style.CTRL, fill="muted!35")
    a.path([(-0.2, 0.62), (0.2, 0.62)], color="muted", width=style.CTRL, dash="dashed")
    book(a, (0.0, 0.37))
    diagram(a)

    b.caption = "a thin board"
    ph.ground(b, -0.5, 0.5, 0.0)
    b.path([(-0.5, 0.3), (0.5, 0.3)], color="muted", width=style.CTRL, dash="dashed")
    top = board(b, -0.5, 0.5, 0.3, sag=0.1, thick=0.035, legs=0.3)
    book(b, tuple(top))
    diagram(b)

    c.caption = "a table"
    ph.ground(c, -0.5, 0.5, 0.0)
    c.path([(-0.5, 0.45), (0.5, 0.45)], color="muted", width=style.CTRL, dash="dashed")
    top = board(c, -0.5, 0.5, 0.45, sag=0.025, thick=0.06, legs=0.45)
    book(c, tuple(top))
    diagram(c)
