"""S15, Chapter 10, fig:rot-predict (the Predict of the opening). A bicycle wheel seen from the side that turns
counterclockwise at a steady rate about its axle, with point A on a spoke near the hub and point B on the rim, on
the same line from the axle. (The answer is in sec:rot-angular-velocity: both turn through the same angle, but B
moves faster, since its speed grows with its distance from the axis.)
"""

import math

from _s15_10a import unit, wheel

from phb.figlib import figure, style

R = 1.0                    # the radius of the wheel, units of the drawing
SPOKE = 35.0               # the spoke of A and B, degrees (a spoke of wheel(), 12 spokes from 5 degrees)
R_A = 0.42                 # A on the spoke, near the hub

ALT = ("A bicycle wheel seen from the side, with twelve spokes and its axle at the centre, marked by a small circle "
       "with a dot. A curved arrow outside the rim at the upper left shows that the wheel turns counterclockwise. "
       "Two dots lie on the same spoke, up and to the right of the axle: point A near the hub, and point B on the "
       "rim.")


@figure("s15-10-predict", size=(2.3, 2.2), alt=ALT)
def predict(c):
    wheel(c, (0.0, 0.0), R, spokes=12)
    c.arc((0.0, 0.0), 1.16 * R, 110, 170, arrow="->", color="accent", width=style.VECTOR)
    u = unit(SPOKE)
    c.point(tuple(R_A * u), "A", pos=SPOKE - 90 + 5, r=2.0)
    c.point(tuple(0.95 * R * u), "B", pos=SPOKE, r=2.0)
