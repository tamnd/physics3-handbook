"""F3, Chapter 1, fig:vec-head-tail. The head-to-tail rule, the parallelogram rule and the difference.

a = (2.0, 0.6) and b = (0.8, 1.4) in each panel; the sum is (2.8, 2.0) and the difference a - b = (1.2, -0.8). The
moving figure vector-sum lets the reader drag the tips.
"""

import numpy as np

from phb.figlib import FULL, figure, style

A = np.array([2.0, 0.6])
B = np.array([0.8, 1.4])
O = np.zeros(2)

ALT = ("Three panels with the same two arrows a and b. (a) b starts at the tip of a, and the sum a + b goes from the "
       "tail of a to the tip of b. (b) a and b start at one point; dashed copies complete a parallelogram, and a + b "
       "is its diagonal from the common point. (c) a and b start at one point, and a minus b is the arrow from the "
       "tip of b to the tip of a.")


@figure("f3-01-head-tail", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def headtail(p, q, r):
    p.arrow(O, A, label="\\mathbf{a}", at=0.5, pos="below right")
    p.arrow(A, A + B, label="\\mathbf{b}", at=0.5, pos="right")
    p.arrow(O, A + B, color="accent", width=style.CURVE, label="\\mathbf{a} + \\mathbf{b}", at=0.5,
            pos="above left")
    p.caption = "head to tail"

    q.helper(A, A + B)
    q.helper(B, A + B)
    q.arrow(O, A, label="\\mathbf{a}", at=0.5, pos="below right")
    q.arrow(O, B, label="\\mathbf{b}", at=0.5, pos="left")
    q.arrow(O, A + B, color="accent", width=style.CURVE, label="\\mathbf{a} + \\mathbf{b}", at=0.62,
            pos="above left")
    q.caption = "parallelogram"

    r.arrow(O, A, label="\\mathbf{a}", at=0.5, pos="below right")
    r.arrow(O, B, label="\\mathbf{b}", at=0.5, pos="left")
    r.arrow(B, A, color="accent", width=style.CURVE, label="\\mathbf{a} - \\mathbf{b}", at=0.5,
            pos="above right")
    r.caption = "difference"
    for c in (p, q, r):
        c.point(O, r=1.4)
