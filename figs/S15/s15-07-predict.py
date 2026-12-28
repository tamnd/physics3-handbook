"""S15, Chapter 7, fig:mom-predict (the Predict of the opening). A cart of mass m rolls to the right along a level
track toward a second cart of the same mass at rest. What does the first cart do after the hit? (The answer is in
sec:mom-elastic: if the collision is elastic, it stops, and the second cart moves off with its velocity.)
"""

from _s15_03a import open_arrow
from _s15_06a import positive
from _s15_07a import CW, track, trolley

from phb.figlib import figure

X1, X2, Y = 0.55, 2.15, 0.62

ALT = ("Two carts of the same mass on a level track, each marked m. The left cart has an open arrow above it that "
       "points to the right, marked v 1. The right cart is marked v 2 = 0. A thin arrow between the carts, marked "
       "positive, points to the right.")


@figure("s15-07-predict", size=(2.8, 1.0), alt=ALT)
def predict(c):
    track(c, 0.0, 2.75, 0.0)
    trolley(c, X1, 0.0, label="m")
    trolley(c, X2, 0.0, label="m")
    open_arrow(c, (X1 - 0.3, Y - 0.12), (X1 + 0.4, Y - 0.12))
    c.label((X1 + 0.05, Y - 0.04), "v_1", pos="above", gap=3)
    c.label((X2, Y - 0.2), "v_2 = 0", pos="above", gap=3)
    positive(c, (X1 + CW / 2 + 0.25, 0.2), 0.5)
