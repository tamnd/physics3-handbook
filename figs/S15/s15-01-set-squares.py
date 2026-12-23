"""S15, Chapter 1, fig:fan-set-squares (sec:fan-sine-cosine). (a) The set square with 30 and 60 degrees: the right
triangle with the sides 1, sqrt 3 and 2, drawn solid, and its mirror half dashed below it, so that the two make an
equilateral triangle of side 2. (b) The set square with 45 degrees: the sides 1, 1 and sqrt 2, drawn solid, and the
other half of the square of side 1 dashed above it. Both to one scale.
"""

import math

import numpy as np

from _s15_01a import mid

from phb.figlib import figure, style

R3 = math.sqrt(3.0)

ALT = ("Two panels, drawn to one scale. (a) A right triangle with a long bottom side marked root 3, a short upright "
       "side on the right marked 1, and a slanted side marked 2. Its angle at the lower left is marked 30 degrees "
       "and its angle at the top is marked 60 degrees, with a small square at the right angle. A dashed copy of the "
       "triangle, turned over, lies below it, and the two together make a triangle with three equal sides. (b) A "
       "right triangle with two short sides marked 1, at the bottom and on the right, and a slanted side marked "
       "root 2. Its two sharp angles are each marked 45 degrees. A dashed outline above it completes a square.")


@figure("s15-01-set-squares", size=(5.0, 2.3), panels=2, ratios=(1.55, 1.0), alt=ALT)
def set_squares(a, b):
    a.caption = "half of an equilateral triangle"
    b.caption = "half of a square"
    A, B, C = np.array([0.0, 0.0]), np.array([R3, 0.0]), np.array([R3, 1.0])
    a.path([tuple(A), tuple(B), tuple(C)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    a.path([tuple(A), (R3, -1.0), tuple(B)], color="muted", width=style.CTRL, dash="dashed")
    a.right_angle(tuple(B), tuple(A), tuple(C), s=6)
    a.angle(tuple(A), tuple(B), tuple(C), r"30^\circ", r=20)
    a.angle(tuple(C), tuple(A), tuple(B), r"60^\circ", r=14)
    a.label(mid(A, C), "2", pos="above left", gap=3)
    a.label(mid(B, C), "1", pos="right", gap=4)
    a.label(mid(A, B), r"\sqrt{3}", pos="below", gap=3)

    P, Q, S = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([1.0, 1.0])
    b.path([tuple(P), tuple(Q), tuple(S)], color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    b.path([tuple(P), (0.0, 1.0), tuple(S)], color="muted", width=style.CTRL, dash="dashed")
    b.right_angle(tuple(Q), tuple(P), tuple(S), s=6)
    b.angle(tuple(P), tuple(Q), tuple(S), r"45^\circ", r=20)
    b.angle(tuple(S), tuple(P), tuple(Q), r"45^\circ", r=14)
    b.label(mid(P, S), r"\sqrt{2}", pos="above left", gap=3)
    b.label(mid(Q, S), "1", pos="right", gap=4)
    b.label(mid(P, Q), "1", pos="below", gap=4)
