"""S15, Chapter 7, fig:mom-opening (the opening). Two toy cars roll toward each other on a table, a moment before
they hit, the positive direction to the right. The left car moves to the right (v_1 > 0), the right car to the left
(v_2 < 0). The velocities are open arrows, not to scale.
"""

from _s15_03a import open_arrow
from _s15_06a import crash_car, positive

from phb.figlib import figure
from phb.figlib import physics as ph

S = 1.35                    # the length of a car
Y = 0.95                    # the height of the velocity arrows

ALT = ("Two toy cars on a table, the left one facing right and the right one facing left, with a gap between their "
       "fronts. Above the left car an open arrow points to the right, marked v 1. Above the right car an open arrow "
       "points to the left, marked v 2. A thin arrow between the cars, marked positive, points to the right.")


@figure("s15-07-opening", size=(5.0, 1.45), alt=ALT)
def opening(c):
    ph.ground(c, -0.1, 5.1, 0.0)
    f1 = crash_car(c, 0.3, 0.0, s=S, zone=None)
    f2 = crash_car(c, 4.7, 0.0, s=S, facing=-1, zone=None)
    open_arrow(c, (f1 - 0.95, Y), (f1 - 0.15, Y))
    c.label((f1 - 0.55, Y + 0.08), "v_1", pos="above", gap=3)
    open_arrow(c, (f2 + 0.85, Y), (f2 + 0.15, Y))
    c.label((f2 + 0.5, Y + 0.08), "v_2", pos="above", gap=3)
    positive(c, (2.2, 0.55), 0.6)
