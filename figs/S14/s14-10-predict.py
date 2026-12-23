"""S14, Chapter 10, fig:frc-predict (index.md, the Predict). Two boards of the same kind at the same tilt, h / d = 0.30
(PREDICT_HD of _s14_10a.py), lifted together at their upper ends. (a) One book. (b) Two books of the same kind, one on
top of the other. An arrow up at each upper end shows the lift. No numbers.
"""

import numpy as np

from _s14_10a import PREDICT_HD, board, book_on, height

from phb.figlib import figure
from phb.figlib import physics as ph

BH = 0.08                      # the thickness of a book

ALT = ("Two panels. In each, a thin board rests with its lower end on the floor, at the same small tilt, and an "
       "arrow points up at its upper end, marked lift slowly. (a) One book lies on the board. (b) Two books of the "
       "same kind lie on the board, one on top of the other.")


@figure("s14-10-predict", size=(4.7, 1.5), panels=2, share=True, alt=ALT)
def predict(a, b):
    for p, n, cap in ((a, 1, "one book"), (b, 2, "two books")):
        p.caption = cap
        s = board(p, -0.5, 1.0, height(PREDICT_HD), prop=False)
        for k in range(n):
            book_on(p, ph.Slope(s.foot + k * BH * s.n, s.angle, s.length, 1), 0.5, h=BH)
        top = s.at(0.97, -0.035)
        p.arrow(tuple(top + (0.0, 0.04)), tuple(top + (0.0, 0.3)), color="ink")
        p.text(tuple(top + (0.0, 0.3)), "lift slowly", pos="left", gap=3)
