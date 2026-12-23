"""S14, Chapter 8, fig:trd-two-blocks (ex:trd-blocks; the still of the moving figure trd-systems). Block A of 2.0 kg and
block B of 3.0 kg side by side on a smooth floor, a push of the hand of 10 N on A (MA, MB, PUSH, F_AB of _s14_08a.py):
a = 2.0 m/s^2, the push of A on B 6.0 N. Three rows, one for each choice of the system. Left: the blocks with the hand
arrow and the dashed boundary. Right: the forces along the floor on that system from a dot, to scale (K inches for each
newton). (a) A and B: the push of the hand only. (b) B: the push of A, 6.0 N. (c) A: the push of the hand, 10 N, and
the push of B, 6.0 N back. The push of A on B (b) and the push of B on A (c) are an interaction pair: one stroke each.
The forces up and down balance and are not drawn. One canvas in inches.
"""

import numpy as np

from _s14_08a import F_AB, MA, MB, PUSH, dashed_box, pair_marks

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.1                              # inches for each newton
ROWS = (1.95, 1.15, 0.35)            # the middle height of each row
XA, WA, HA = 0.45, 0.42, 0.3         # block A: left side, width, height
WB, HB = 0.5, 0.36                   # block B
XD = 3.05                            # the dot of each free-body diagram
XN = XD + K * PUSH + 0.25            # the names of the systems, right of the diagrams
assert (MA, MB, PUSH, F_AB) == (2.0, 3.0, 10.0, 6.0)

ALT = ("Three rows. In each row, on the left, a small block A and a larger block B stand side by side on a floor, "
       "and a short arrow pushes A to the right from the left. On the right of each row, a dot with its forces "
       "and the words on A and B, on B or on A. (a) A dashed box goes around both blocks. The dot has one arrow "
       "to the right, marked push of the hand, 10 N. (b) The dashed box goes around B only. The dot has one "
       "shorter arrow to the right, marked push of A, 6.0 N. (c) The dashed box goes around A only. The dot has "
       "a long arrow to the right, marked push of the hand, 10 N, and a shorter arrow to the left, marked push of "
       "B, 6.0 N. The push of A in (b) and the push of B in (c) carry one small stroke each.")


def blocks(c, y, box, tag):
    """One row of the scene with its middle height at y: the floor, the blocks, the push of the hand and the dashed
    boundary around the blocks named in box ("AB", "B" or "A")."""
    fl = y - 0.18
    ph.ground(c, XA - 0.4, XA + WA + WB + 0.2, fl)
    ph.block(c, (XA + WA / 2, fl + HA / 2), WA, HA)
    ph.block(c, (XA + WA + WB / 2, fl + HB / 2), WB, HB)
    c.text((XA + WA / 2, fl + HA / 2), "A", pos="center")
    c.text((XA + WA + WB / 2, fl + HB / 2), "B", pos="center")
    ph.force(c, (XA - 0.3, fl + HA / 2), (0.28, 0.0), kind="push")
    x0 = {"AB": XA, "B": XA + WA, "A": XA}[box] - 0.05
    x1 = {"AB": XA + WA + WB, "B": XA + WA + WB, "A": XA + WA}[box] + 0.05
    dashed_box(c, x0, fl + 0.02, x1, fl + HB + 0.07)
    c.text((0.0, fl + HB + 0.07), tag, pos="right")


@figure("s14-08-two-blocks", size=(5.3, 2.4), alt=ALT)
def two_blocks(c):
    a_ = np.array([XD, ROWS[0]])
    blocks(c, ROWS[0], "AB", "(a)")
    ph.force(c, a_, (K * PUSH, 0.0), kind="push")
    c.point(a_, r=1.8)
    c.text((XN, ROWS[0]), "on A and B", pos="right")
    c.text(tuple(a_ + (K * PUSH / 2, 0.0)), "push of the hand, 10 N", pos="above", gap=3)

    b_ = np.array([XD, ROWS[1]])
    blocks(c, ROWS[1], "B", "(b)")
    ph.force(c, b_, (K * F_AB, 0.0), kind="push")
    pair_marks(c, b_, (K * F_AB, 0.0))
    c.point(b_, r=1.8)
    c.text((XN, ROWS[1]), "on B", pos="right")
    c.text(tuple(b_ + (K * F_AB / 2, 0.0)), "push of A, 6.0 N", pos="above", gap=3)

    d_ = np.array([XD, ROWS[2]])
    blocks(c, ROWS[2], "A", "(c)")
    ph.force(c, d_, (K * PUSH, 0.0), kind="push")
    ph.force(c, d_, (-K * F_AB, 0.0), kind="push")
    pair_marks(c, d_, (-K * F_AB, 0.0))
    c.point(d_, r=1.8)
    c.text((XN, ROWS[2]), "on A", pos="right")
    c.text(tuple(d_ + (K * PUSH / 2, 0.0)), "push of the hand, 10 N", pos="above", gap=3)
    c.text(tuple(d_ - (K * F_AB / 2, 0.0)), "push of B, 6.0 N", pos="below", gap=3)
