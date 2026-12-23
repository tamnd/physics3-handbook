"""S14, Chapter 10, fig:frc-lab-setup (lab:frc-tilt-board). A board of length L lies with its foot on a level table,
against a heavy book that stops it, and a book lies near its middle. An arrow at the upper end shows where the hand
lifts it slowly. An upright ruler beside the upper end reads the height h of the lower face of the board, and a
dimension line under the table marks the base d from the foot to the point under the upper end. The board is drawn
at the tilt of the paper set, h / d = 0.45 (SURFACES of _s14_10b), on a board of 1.000 m (LAB_L). No numbers.
"""

import math

from _s14_10a import board, book_on
from _s14_10b import LAB_L, SURFACES

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 2.4                                  # units of the drawing for each metre
HD = dict(SURFACES)["paper"]
H = S * LAB_L * HD / math.sqrt(1 + HD * HD)
D = math.sqrt((S * LAB_L) ** 2 - H * H)
assert abs(H / D - 0.45) < 1e-12

ALT = ("A side view of a board on a level table. The lower end of the board, on the left, rests on the table against "
       "a heavy book standing upright, marked heavy book. The upper end, on the right, is lifted, and an arrow at it "
       "points up, marked lift slowly. A book lies on the board near its middle, marked book. Under the board is "
       "written board of length L. An upright ruler with marks stands on the table beside the upper end, marked "
       "ruler. A double arrow beside the ruler, from the table to the lower face of the board, is marked h. A double "
       "arrow under the table, from the foot of the board to the point under the upper end, is marked d.")


@figure("s14-10-lab-setup", size=(4.4, 2.0), aspect="equal", alt=ALT)
def lab_setup(c):
    s = board(c, 0.0, S * LAB_L, H, prop=False, ground=(0.75, 0.75))
    # the heavy book that stops the foot
    c.path([(-0.16, 0.0), (-0.01, 0.0), (-0.01, 0.42), (-0.16, 0.42)], color="ink", width=style.CTRL, closed=True,
           fill="muted!50")
    c.text((-0.16, 0.30), "heavy book", pos="left", gap=3)
    b = book_on(c, s, 0.5 * S * LAB_L, w=0.5, h=0.11)
    c.text(tuple(b.side("top")), "book", pos="above", gap=5)
    c.text((0.62 * D, 0.20), "board of length $L$", pos="center")
    # the ruler, upright, touching the upper end of the board
    x0, x1, top = D + 0.01, D + 0.11, H + 0.3
    c.path([(x0, 0.0), (x1, 0.0), (x1, top), (x0, top)], color="ink", width=style.CTRL, closed=True,
           fill="muted!12")
    for k in range(1, int(top / (0.05 * S)) + 1):
        y = k * 0.05 * S
        c.path([(x0, y), (x0 + (0.06 if k % 2 == 0 else 0.035), y)], color="ink", width=style.CTRL)
    c.text((x1, top - 0.08), "ruler", pos="right", gap=3)
    # the lift
    c.path([(D - 0.12, H + 0.06), (D - 0.12, H + 0.5)], color="ink", width=style.VECTOR, arrow="->")
    c.text((D - 0.12, H + 0.5), "lift slowly", pos="left", gap=3)
    # h beside the ruler, d under the table
    ph.dimension(c, (x1, 0.0), (x1, H), "h", offset=-0.22)
    ph.dimension(c, (0.0, 0.0), (D, 0.0), "d", offset=-0.36)
