"""S14, Chapter 10, fig:frc-similar (sec:frc-slope-parts). (a) A book on the board of ex:frc-book-parts (L : h : d =
1.0 : 0.60 : 0.80, BOOK_* of _s14_10a.py). The weight from the centre of the book, and its two parts: F_par down the
slope (0.60 of the weight) and F_perp into the slope (0.80 of the weight), with dashed lines that complete the
rectangle. The angle between the weight and F_perp and the angle at the foot of the slope carry the same mark.
(b) The triangle of the slope (L, h, d) beside the triangle of the forces (F_g, F_perp, then F_par tip to tail), drawn
a little smaller, with the same angle marked in each and the right angles marked. No numbers.
"""

import numpy as np

from _s14_10a import BOOK_D, BOOK_H, BOOK_L, book_on, ramp, slope

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 1.6                        # units for each metre in (a)
W = 0.62                       # the length of the weight in (a)
R = 14                         # the radius of the angle marks, points

ALT = ("Two panels. (a) A book lies on a slope that rises to the right. From the middle of the book an arrow points "
       "straight down, marked F g. Two thinner arrows start at the same point: one down the slope, marked F parallel, "
       "and one into the slope, marked F perp. Dashed lines join their tips to the tip of the weight and make a "
       "rectangle. Two arcs mark the angle at the foot of the slope and the angle between the weight and F perp. "
       "(b) On the left, a right triangle with sides L, h and d, the angle at its foot marked. On the right, a "
       "smaller triangle of three arrows: F g straight down, F perp from the same start down and to the right, and "
       "F parallel from the tip of F perp to the tip of F g. Its right angle is marked, and the angle between F g and "
       "F perp has the same arc as the foot of the slope.")


@figure("s14-10-similar", size=(5.3, 2.2), panels=2, ratios=(1.15, 1.0), alt=ALT)
def similar(a, b):
    a.caption = "the weight and its parts"
    b.caption = "two similar triangles"
    L, h, d = S * BOOK_L, S * BOOK_H, S * BOOK_D
    s = ramp(a, 0.0, L, h, ground=(0.15, 0.2))
    a.angle((0.0, 0.0), (d, 0.0), (d, h), r=R)
    bk = book_on(a, s, 0.62 * L, w=0.42, h=0.1)
    p = bk.center
    tw = ph.force(a, p, (0.0, -W), kind="weight")
    par, perp = -W * BOOK_H * s.u, -W * BOOK_D * s.n
    a.arrow(tuple(p), tuple(p + par), color="series1", width=style.VECTOR)
    a.arrow(tuple(p), tuple(p + perp), color="series1", width=style.VECTOR)
    a.helper(tuple(p + par), tuple(tw))
    a.helper(tuple(p + perp), tuple(tw))
    a.angle(tuple(p), tuple(tw), tuple(p + perp), r=R)
    a.label(tuple(tw), "F_g", pos="below", gap=3, color="series1")
    a.label(tuple(p + par), r"F_\parallel", pos="left", gap=3, color="series1")
    a.label(tuple(p + perp), r"F_\perp", pos="right", gap=3, color="series1")

    k = 1.1                                    # the slope triangle of (b), units for each metre
    L2, h2, d2 = k * BOOK_L, k * BOOK_H, k * BOOK_D
    A, B, C = np.array([0.0, 0.0]), np.array([d2, 0.0]), np.array([d2, h2])
    b.path([tuple(A), tuple(B), tuple(C)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    b.angle(tuple(A), tuple(B), tuple(C), r=R)
    b.right_angle(tuple(B), tuple(A), tuple(C))
    sl = slope(A, L2, h2)
    b.label(tuple((A + C) / 2), "L", pos="above left", gap=3)
    b.label(tuple((B + C) / 2), "h", pos="right", gap=4)
    b.label(tuple((A + B) / 2), "d", pos="below", gap=4)
    F = 0.85                                   # the length of the weight in (b)
    P = np.array([d2 + 0.45, h2 + 0.05])
    Q = P + (0.0, -F)
    Rr = P - F * BOOK_D * sl.n
    b.arrow(tuple(P), tuple(Q), color="series1", width=ph.FORCE)
    b.arrow(tuple(P), tuple(Rr), color="series1", width=style.VECTOR)
    b.arrow(tuple(Rr), tuple(Q), color="series1", width=style.VECTOR)
    b.angle(tuple(P), tuple(Q), tuple(Rr), r=R)
    b.right_angle(tuple(Rr), tuple(P), tuple(Q))
    b.label(tuple((P + Q) / 2), "F_g", pos="left", gap=3, color="series1")
    b.label(tuple((P + Rr) / 2), r"F_\perp", pos="above right", gap=2, color="series1")
    b.label(tuple((Rr + Q) / 2), r"F_\parallel", pos="below right", gap=2, color="series1")
