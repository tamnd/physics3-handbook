"""S15, Chapter 1, fig:fan-lab-setup (lab:fan-tilt; not to scale). A board of 1.2 m whose lower end rests on the floor,
with a mark at L = 1.000 m from that end; a stack of books under the mark raises it to the height h (drawn at h =
0.236 m, the fourth height of LAB_H_TRUE in _s15_01b.py; board_on_books of _s15_01a.py). A phone lies on the board,
screen up, its long side along the board, held by a strip of masking tape at its lower edge, with its axes y up the
board and z out of the screen. The phone and the tape are drawn larger than to scale.
"""

import math

import numpy as np

from _s15_01a import board_on_books

from phb.figlib import figure, style
from phb.figlib import physics as ph

LB, L, H = 1.2, 1.0, 0.236
T = math.degrees(math.asin(H / L))
PW, PH = 0.24, 0.03            # the phone, larger than to scale
AT = 0.5                       # the middle of the phone along the board

ALT = ("A board rests with its lower end on the floor at the left and rises to the right onto a stack of books. A "
       "mark across the board stands above the front edge of the books. A double arrow along the board from its "
       "lower end to the mark is marked L. A vertical double arrow from the floor up to the board at the mark is "
       "marked h. A phone lies on the board halfway up, held by a strip of tape at its lower edge. Two short arrows "
       "leave the phone: y up along the board and z square to the board, out of the screen.")


@figure("s15-01-lab-setup", size=(4.4, 2.0), alt=ALT)
def lab_setup(c):
    s, h = board_on_books(c, 0.0, T, LB, at=L / LB, ground=(0.2, 0.25))
    assert abs(h - H) < 1e-9
    m0, m1 = s.at(L, 0.0), s.at(L, -0.04)
    c.path([tuple(m1), tuple(m0 + 0.012 * s.n)], color="ink", width=style.CURVE)
    ph.dimension(c, (0.0, 0.0), (L * math.cos(math.radians(T)), H), "L", offset=0.34)
    foot = np.array([L * math.cos(math.radians(T)), 0.0])
    ph.dimension(c, foot, (foot[0], H), "h", offset=0.1)
    phone = ph.Body(s.at(AT, PH / 2), PW, PH, s.tilt)
    c.path([tuple(p) for p in phone.outline()], color="ink", width=style.CTRL, closed=True, fill="muted!60")
    tape = ph.Body(s.at(AT - PW / 2 - 0.012, PH / 2 - 0.004), 0.05, PH + 0.008, s.tilt)
    c.path([tuple(p) for p in tape.outline()], color="ink", width=style.CONSTR, closed=True, fill="muted!25")
    ph.coord_axes(c, s.at(AT - PW / 2 + 0.03, PH + 0.06), length=0.13, labels=("y", "z"), angle=s.tilt)
    c.text(tuple(s.at(AT - PW / 2 - 0.02, 0.0)), "tape", pos="above left", gap=4)
    c.text(tuple(s.at(AT + PW / 2, PH)), "phone", pos="above right", gap=4)
    c.text((foot[0] + 0.36, H / 2), "books", pos="right", gap=2)
