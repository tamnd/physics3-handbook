"""S15, Chapter 2, fig:wrk-lab-setup (lab:wrk-ramp; not to scale). A board about 1.5 m long whose lower end rests on
the floor, with a mark across it at L = 1.200 m from that end (LAB_L of _s15_02a.py); a stack of books under the mark
raises it to the height h (drawn at h = 0.502 m, the last height of LAB_H; board_on_books of _s15_01a.py). The bag of
books sits on the board near its lower end, and a luggage scale hooked on its handle runs along the board to the hand
that drags it. The bag, the scale and the hand are drawn larger than to scale.
"""

import math

from _s15_01a import board_on_books
from _s15_02a import LAB_H, LAB_L
from _s15_02b import bag, hand, luggage_scale

from phb.figlib import figure, style
from phb.figlib import physics as ph

LB = 1.5                       # the board as drawn (m)
H = LAB_H[-1]
T = math.degrees(math.asin(H / LAB_L))
BW, BH, AT = 0.2, 0.13, 0.3    # the bag, larger than to scale, and the middle of its base along the board (m)

ALT = ("A board rests with its lower end on the floor at the left and rises to the right onto a stack of books. A "
       "mark across the board stands above the front edge of the books. A bag sits on the board near its lower end. "
       "A luggage scale is hooked on the handle of the bag and runs up along the board to a hand that holds it. A "
       "double arrow above the board, from its lower end to the mark, is marked L. A vertical double arrow from the "
       "floor up to the board at the mark is marked h.")


@figure("s15-02-lab-setup", size=(4.6, 2.4), alt=ALT)
def lab_setup(c):
    s, h = board_on_books(c, 0.0, T, LB, at=LAB_L / LB, ground=(0.2, 0.25))
    assert abs(h - H) < 1e-9
    m0, m1 = s.at(LAB_L, 0.0), s.at(LAB_L, -0.04)
    c.path([tuple(m1), tuple(m0 + 0.012 * s.n)], color="ink", width=style.CURVE)
    grip, _ = bag(c, s.at(AT, BH / 2), BW, BH, angle=T)
    end = luggage_scale(c, grip, T, length=0.3, w=0.05)
    hand(c, end + 0.012 * s.u, s=0.14, angle=T + 180)
    ph.dimension(c, (0.0, 0.0), tuple(s.at(LAB_L, 0.0) - 0.04 * s.n), "L", offset=0.62)
    foot = (LAB_L * math.cos(math.radians(T)), 0.0)
    ph.dimension(c, foot, (foot[0], H), "h", offset=0.1)
    c.text(tuple(s.at(AT - BW / 2, BH)), "bag", pos="above left", gap=3)
    c.text(tuple(s.at(LB, 0.0)), "board", pos="above right", gap=3)
    c.text((foot[0] + 0.36, H / 2), "books", pos="right", gap=2)
    c.text(tuple(grip + 0.1 * s.u + 0.12 * s.n), "luggage scale", pos="above", gap=2)
