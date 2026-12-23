"""S15, Chapter 1, fig:fan-slope-ratios (sec:fan-sine-cosine). (a) The board of S14 Chapter 10 as a slope: a board
at 31 degrees rests on a stack of books, with its length L along the board, its height h straight up from the floor
to its top end and its base d along the floor (dimension lines, no numbers). (b) The same slope as a right
triangle with theta at its foot and the right angle marked, its sides named h, d and L, and beside it the three
ratios sin theta = h/L, cos theta = d/L and tan theta = h/d.
"""

import numpy as np

from _s15_01a import board_on_books, cosd, mid, sind

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = 31.0                        # the angle of the board, degrees (h/d = 0.6)
L = 2.2

ALT = ("Two panels. (a) A board rests with its lower end on the floor and its upper part on a stack of books, so "
       "that it rises to the right. Dimension lines mark its length L along the board, its height h straight up "
       "from the floor to its top end, and its base d along the floor. (b) A right triangle of the same shape, "
       "with the angle theta at its foot and a small square at the right angle. Its slanted side is marked L, its "
       "upright side h and its bottom side d. To the right stand three lines: sin theta equals h over L, cos theta "
       "equals d over L, and tan theta equals h over d.")


@figure("s15-01-slope-ratios", size=(5.2, 1.9), panels=2, ratios=(1.0, 1.2), share=False, alt=ALT)
def slope_ratios(a, b):
    a.caption = "a board as a slope"
    b.caption = "the triangle and its ratios"
    s, _ = board_on_books(a, 0.0, T, L, at=0.86)
    top = s.at(L, 0.0)
    d, h = top[0], top[1]
    ph.dimension(a, (0.0, -0.4), (d, -0.4), "d")
    a.path([(d, top[1]), (d + 0.42, top[1])], color="muted", width=style.CONSTR)
    ph.dimension(a, (d + 0.34, 0.0), (d + 0.34, h), "h")
    ph.dimension(a, tuple(s.at(0.0, 0.18)), tuple(s.at(L, 0.18)), "L")

    k = 1.25                                   # the triangle of (b), units for each unit of (a)
    A, B, C = np.array([0.0, 0.0]), np.array([k * L * cosd(T), 0.0]), np.array([k * L * cosd(T), k * L * sind(T)])
    b.path([tuple(A), tuple(B), tuple(C)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    b.right_angle(tuple(B), tuple(A), tuple(C), s=6)
    b.angle(tuple(A), tuple(B), tuple(C), r"\theta", r=17)
    b.label(mid(A, C), "L", pos="above left", gap=3)
    b.label(mid(B, C), "h", pos="right", gap=4)
    b.label(mid(A, B), "d", pos="below", gap=4)
    x = B[0] + 0.75
    for i, t in enumerate((r"\sin\theta = h/L", r"\cos\theta = d/L", r"\tan\theta = h/d")):
        b.label((x, C[1] * (0.85 - 0.38 * i)), t, pos="right", gap=0)
