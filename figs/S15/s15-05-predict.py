"""S15, Chapter 5, fig:pwr-predict (the Predict of the opening). Two cars of the same shape on a level road, one
above the other. The engine of the lower car gives twice the power of the upper one. Each has an open arrow for its
top speed: v_top for the upper car, a question mark for the lower one.
"""

from _s15_03a import car, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two cars of the same shape drive to the right on two level roads, one above the other. The upper car is "
       "marked P and has an open arrow ahead of it marked v. The lower car, shaded, is marked 2P and has an "
       "open arrow ahead of it marked with a question mark.")


@figure("s15-05-predict", size=(3.0, 1.45), alt=ALT)
def predict(c):
    for y, fill, name, speed in ((1.0, "white", "P", "v"), (0.0, "accent!25", "2P", "?")):
        ph.ground(c, 0.0, 3.0, y)
        car(c, 1.3, y, s=1.1, fill=fill)
        c.label((0.75, y + 0.55), name, pos="above", gap=3)
        open_arrow(c, (1.5, y + 0.25), (2.4, y + 0.25))
        c.label((1.95, y + 0.3), speed, pos="above", gap=4)
