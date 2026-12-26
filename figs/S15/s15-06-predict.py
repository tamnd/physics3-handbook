"""S15, Chapter 6, fig:imp-predict (the Predict of the opening). Two cars of the same mass drive at the same speed
into a rigid barrier, one above the other. The upper car has a stiff front (shaded grey), the lower car a crumple
zone (shaded in the accent). Each has an open arrow v for its velocity. Which car feels the larger force?
"""

from _s15_03a import open_arrow
from _s15_06a import crash_car

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Two cars of the same mass drive to the right toward a rigid barrier, one above the other, each with an open "
       "arrow v in front of it. The front of the upper car is shaded grey and marked stiff front. The front of the "
       "lower car is shaded and marked crumple zone.")


@figure("s15-06-predict", size=(2.8, 1.9), alt=ALT)
def predict(c):
    for y, zone, words in ((1.0, "muted!45", "stiff front"), (0.0, "accent!30", "crumple zone")):
        ph.ground(c, -0.05, 2.3, y)
        front = crash_car(c, 0.0, y, s=1.2, zone=zone)
        c.text((1.3, y + 0.62), words, pos="center")
        open_arrow(c, (front + 0.1, y + 0.3), (front + 0.75, y + 0.3))
        c.label((front + 0.42, y + 0.24), "v", pos="below", gap=3)
        ph.wall(c, 2.15, y, y + 0.75, side="right")
